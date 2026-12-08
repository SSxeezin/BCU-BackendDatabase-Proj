
import os
import pyodbc

from flask import Blueprint, Flask, jsonify, request


# ==================================================
# 1. DATABASE CONFIGURATION
# ==================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "VideoGames (1).accdb"
)


def get_db_connection():
    """Connect to the Microsoft Access database."""

    connection_string = (
        r"DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};"
        f"DBQ={DATABASE_PATH};"
    )

    return pyodbc.connect(connection_string)


# ==================================================
# 2. API BLUEPRINT
# ==================================================

collection_bp = Blueprint("collection", __name__)

VALID_STATUSES = ["Owned", "Played", "Wanted"]


# ==================================================
# 3. VIEW ALL GAMES
# ==================================================

def view_all_games():
    """Retrieve all games from the Games table."""

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                game_id,
                Title,
                Description,
                release_date,
                developer_name
            FROM Games
        """)

        results = cursor.fetchall()

        return [
            {
                "game_id": row[0],
                "title": row[1],
                "description": row[2],
                "release_date": str(row[3]) if row[3] else None,
                "developer_name": row[4]
            }
            for row in results
        ]

    finally:
        connection.close()


# ==================================================
# 4. VIEW USER COLLECTION
# ==================================================

def view_collection(user_id):
    """Retrieve all games belonging to a user."""

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                Collections.collection_id,
                Collections.game_id,
                Games.Title,
                Collections.Status
            FROM Collections
            INNER JOIN Games
                ON Collections.game_id = Games.game_id
            WHERE Collections.user_id = ?
        """, (user_id,))

        results = cursor.fetchall()

        return [
            {
                "collection_id": row[0],
                "game_id": row[1],
                "title": row[2],
                "status": row[3]
            }
            for row in results
        ]

    finally:
        connection.close()


# ==================================================
# 5. ADD GAME TO COLLECTION
# ==================================================

def add_game_to_collection(user_id, game_id, status):
    """Add a game to a user's collection."""

    if status not in VALID_STATUSES:
        return False, "Invalid status."

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        # Check whether the game exists.
        cursor.execute(
            "SELECT COUNT(*) FROM Games WHERE game_id = ?",
            (game_id,)
        )

        if cursor.fetchone()[0] == 0:
            return False, "Game does not exist."

        # Check for duplicate collection entries.
        cursor.execute("""
            SELECT COUNT(*)
            FROM Collections
            WHERE user_id = ? AND game_id = ?
        """, (user_id, game_id))

        if cursor.fetchone()[0] > 0:
            return False, "This game is already in the collection."

        # Insert the game.
        cursor.execute("""
            INSERT INTO Collections (user_id, game_id, [Status])
            VALUES (?, ?, ?)
        """, (user_id, game_id, status))

        connection.commit()

        return True, "Game successfully added to collection."

    finally:
        connection.close()


# ==================================================
# 6. REMOVE GAME FROM COLLECTION
# ==================================================

def remove_game_from_collection(user_id, game_id):
    """Remove a game from a user's collection."""

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM Collections
            WHERE user_id = ? AND game_id = ?
        """, (user_id, game_id))

        if cursor.fetchone()[0] == 0:
            return False, "Game not found in this collection."

        cursor.execute("""
            DELETE FROM Collections
            WHERE user_id = ? AND game_id = ?
        """, (user_id, game_id))

        connection.commit()

        return True, "Game successfully removed from collection."

    finally:
        connection.close()


# ==================================================
# 7. UPDATE GAME STATUS
# ==================================================

def update_game_status(user_id, game_id, new_status):
    """Update the status of a game in a user's collection."""

    if new_status not in VALID_STATUSES:
        return False, "Invalid status."

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM Collections
            WHERE user_id = ? AND game_id = ?
        """, (user_id, game_id))

        if cursor.fetchone()[0] == 0:
            return False, "Game not found in this collection."

        cursor.execute("""
            UPDATE Collections
            SET [Status] = ?
            WHERE user_id = ? AND game_id = ?
        """, (new_status, user_id, game_id))

        connection.commit()

        return True, "Game status successfully updated."

    finally:
        connection.close()


# ==================================================
# 8. GET ALL GAMES ENDPOINT
# ==================================================

@collection_bp.route("/api/games", methods=["GET"])
def get_all_games():

    try:
        games = view_all_games()

        return jsonify({
            "success": True,
            "total_games": len(games),
            "games": games
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to retrieve games."
        }), 500


# ==================================================
# 9. GET USER COLLECTION ENDPOINT
# ==================================================

@collection_bp.route(
    "/api/collection/<int:user_id>",
    methods=["GET"]
)
def get_user_collection(user_id):

    try:
        games = view_collection(user_id)

        return jsonify({
            "success": True,
            "user_id": user_id,
            "collection": games
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to retrieve game collection."
        }), 500


# ==================================================
# 10. POST ADD GAME ENDPOINT
# ==================================================

@collection_bp.route(
    "/api/collection/<int:user_id>",
    methods=["POST"]
)
def add_game_endpoint(user_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Request must contain JSON data."
        }), 400

    game_id = data.get("game_id")
    status = data.get("status")

    if isinstance(game_id, bool):
        return jsonify({
            "success": False,
            "message": "Game ID must be a number."
        }), 400

    try:
        game_id = int(game_id)
    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Game ID must be a number."
        }), 400

    if game_id <= 0 or not isinstance(status, str):
        return jsonify({
            "success": False,
            "message": "A valid game ID and status are required."
        }), 400

    if status not in VALID_STATUSES:
        return jsonify({
            "success": False,
            "message": "Invalid status."
        }), 400

    try:
        success, message = add_game_to_collection(
            user_id,
            game_id,
            status
        )

        if not success:
            response_code = (
                404 if message == "Game does not exist." else 409
            )

            return jsonify({
                "success": False,
                "message": message
            }), response_code

        return jsonify({
            "success": True,
            "message": message
        }), 201

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to add game to collection."
        }), 500


# ==================================================
# 11. DELETE REMOVE GAME ENDPOINT
# ==================================================

@collection_bp.route(
    "/api/collection/<int:user_id>/<int:game_id>",
    methods=["DELETE"]
)
def remove_game_endpoint(user_id, game_id):

    try:
        success, message = remove_game_from_collection(
            user_id,
            game_id
        )

        if not success:
            return jsonify({
                "success": False,
                "message": message
            }), 404

        return jsonify({
            "success": True,
            "message": message
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to remove game from collection."
        }), 500


# ==================================================
# 12. PUT UPDATE GAME STATUS ENDPOINT
# ==================================================

@collection_bp.route(
    "/api/collection/<int:user_id>/<int:game_id>",
    methods=["PUT"]
)
def update_game_status_endpoint(user_id, game_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Request must contain JSON data."
        }), 400

    new_status = data.get("status")

    if not isinstance(new_status, str):
        return jsonify({
            "success": False,
            "message": "A valid status is required."
        }), 400

    if new_status not in VALID_STATUSES:
        return jsonify({
            "success": False,
            "message": "Invalid status."
        }), 400

    try:
        success, message = update_game_status(
            user_id,
            game_id,
            new_status
        )

        if not success:
            return jsonify({
                "success": False,
                "message": message
            }), 404

        return jsonify({
            "success": True,
            "message": message
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to update game status."
        }), 500


# ==================================================
# 13. RUN FLASK APPLICATION
# ==================================================

if __name__ == "__main__":

    app = Flask(__name__)

    app.register_blueprint(collection_bp)

    app.run(debug=True)
