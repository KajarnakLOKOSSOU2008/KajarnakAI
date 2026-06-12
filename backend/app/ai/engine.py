"""
KajarnakAI — Moteur IA & RAG
Gestion multi-modeles avec retrieval-augmented generation
"""

from typing import Optional, AsyncGenerator
from dataclasses import dataclass
from enum import Enum

from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.schema import HumanMessage, SystemMessage, AIMessage
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain


class ModelProvider(Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    MISTRAL = "mistral"
    LOCAL = "local"


@dataclass
class ChatMessage:
    role: str
    content: str
    timestamp: Optional[str] = None


@dataclass
class BotConfig:
    name: str
    system_prompt: str
    model_provider: ModelProvider = ModelProvider.OPENAI
    model_name: str = "gpt-4"
    temperature: float = 0.7
    max_tokens: int = 2048
    use_rag: bool = False
    knowledge_base_id: Optional[str] = None


class KajarnakAIEngine:
    """Moteur IA principal — orchestration des modeles et du RAG"""

    def __init__(self, config: BotConfig):
        self.config = config
        self._llm = None
        self._vectorstore = None
        self._chain = None
        self._chat_history: list[ChatMessage] = []
        self._initialize()

    def _initialize(self):
        if self.config.model_provider == ModelProvider.OPENAI:
            self._llm = ChatOpenAI(
                model=self.config.model_name,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
            )
        elif self.config.model_provider == ModelProvider.ANTHROPIC:
            self._llm = ChatAnthropic(
                model=self.config.model_name,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
            )
        if self.config.use_rag and self.config.knowledge_base_id:
            self._setup_rag()

    def _setup_rag(self):
        embeddings = OpenAIEmbeddings()
        self._vectorstore = FAISS.load_local(
            f"data/knowledge_bases/{self.config.knowledge_base_id}",
            embeddings,
        )
        self._chain = ConversationalRetrievalChain.from_llm(
            llm=self._llm,
            retriever=self._vectorstore.as_retriever(search_kwargs={"k": 4}),
            return_source_documents=True,
        )

    async def generate_response(self, user_message: str) -> str:
        messages = [SystemMessage(content=self.config.system_prompt)]
        for msg in self._chat_history[-10:]:
            if msg.role == "user":
                messages.append(HumanMessage(content=msg.content))
            elif msg.role == "assistant":
                messages.append(AIMessage(content=msg.content))
        messages.append(HumanMessage(content=user_message))

        if self._chain and self.config.use_rag:
            result = await self._chain.ainvoke({
                "question": user_message,
                "chat_history": [(m.content, "") for m in self._chat_history if m.role == "user"],
            })
            response = result["answer"]
        else:
            result = await self._llm.ainvoke(messages)
            response = result.content

        self._chat_history.append(ChatMessage(role="user", content=user_message))
        self._chat_history.append(ChatMessage(role="assistant", content=response))
        return response

    async def stream_response(self, user_message: str) -> AsyncGenerator[str, None]:
        async for chunk in self._llm.astream(
            [SystemMessage(content=self.config.system_prompt), HumanMessage(content=user_message)]
        ):
            if chunk.content:
                yield chunk.content

    def reset_history(self):
        self._chat_history = []

    @staticmethod
    async def ingest_documents(knowledge_base_id: str, documents: list[str]):
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.create_documents(documents)
        embeddings = OpenAIEmbeddings()
        vectorstore = FAISS.from_documents(chunks, embeddings)
        vectorstore.save_local(f"data/knowledge_bases/{knowledge_base_id}")
        return len(chunks)
