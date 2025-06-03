from flask_smorest import Blueprint, Api

from app.dtos.embeddings import EmbedIn, EmbedResponse, QueryIn, QueryResponse
from app.services.chroma import ChromaService
from app.services.llm import LLMService
from app.utils.response import success_response
from config import Config

bp = Blueprint("embeddings", __name__, url_prefix="/v1/embeddings")
cfg = Config()
chroma_service = ChromaService(cfg)
llm_service = LLMService(cfg)


@bp.route("/upsert", methods=["POST"])
@bp.arguments(EmbedIn, location="json")
@bp.response(200, EmbedResponse)
def upsert(args):
    texts = args["texts"]
    embs = llm_service.embed(texts)
    ids = [f"id_{i}" for i in range(len(texts))]
    metadatas = [{"source": "api"} for _ in ids]
    chroma_service.upsert(ids, embs, metadatas)
    return success_response(data={"ids": ids, "embeddings": embs})


@bp.route("/query", methods=["POST"])
@bp.arguments(QueryIn, location="json")
@bp.response(201, QueryResponse)
def query(args):
    emb = llm_service.embed([args["text"]])[0]
    res = chroma_service.query(emb, n=args["top_k"])

    payload = {
        "ids": res["ids"][0],
        "distances": res["distances"][0],
        "metadatas": res["metadatas"][0],
    }

    return success_response(data=payload)


def init_embeddings(api: Api):
    api.register_blueprint(bp)
