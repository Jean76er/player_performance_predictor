from flask_restful import Resource, reqparse
from flask import jsonify
from nba_api.stats.static import players

#Args for searching up a player
search_player_get_args = reqparse.RequestParser()
search_player_get_args.add_argument("name", type=str, help="Name is required", required=True)

'''
Endpoint location /players/<player_name>
Purpose: While using GET, to retrieve a player id based on the name a user provides
'''
class PlayerName(Resource):
        def get(self):
            args = search_player_get_args.parse_args()
            name = args["name"]

            list_of_players = players.find_players_by_full_name(name)
            
            return jsonify(list_of_players[0])