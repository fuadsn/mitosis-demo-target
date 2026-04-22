"""Secondary routes — routine CRUD."""
from flask import Blueprint, jsonify

bp = Blueprint("items", __name__)


@bp.route("/items")
def list_items():
    return jsonify(items=[{"id": 1, "name": "widget"}])


@bp.route("/items/<int:item_id>")
def get_item(item_id: int):
    return jsonify(id=item_id, name="widget")
