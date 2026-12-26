"""The DIY featured catalog was permanently retired before the other APIs."""
from flask import Blueprint

from blueprints.version import build_no_cache_response

featured_bp = Blueprint("featured", __name__)


@featured_bp.get("/api/pvzh-diy/v1/featured/version.json")
@featured_bp.get("/api/pvzh-diy/v1/featured/manifest.json")
def retired_catalog():
    return build_no_cache_response({
        "code": "FEATURED_RETIRED", "error": "玩家精选已停止服务。", "website": "https://showcheer.top/",
    }), 410
