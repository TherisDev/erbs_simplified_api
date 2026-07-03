import requests
import logging

class Client(object):
    __ENDPOINT:str = 'https://open-api.bser.io'
    __API_KEY:str = 'api_key_here'
    
    @property
    def __HEADER(self) -> dict[str:str]:
        return {
            'accept': 'application/json',
            'x-api-key': self.__API_KEY,
        }
        
        

    def getUserUID(self, nickname:str) -> str:
        """Get player id using in-game nickname."""

        return self.__fetchData('user/nickname/', {('query', nickname)})['user']
    
    
    
    def getUserMatches(self, userId): 
        """
        List all matches played by a user in the last 90 days.
        If the user has changed his/her nickname, games played before the change will not be yielded from this search.
        """
        return self.__fetchData(f'user/games/uid/{userId}')
    
    
    
    def getUserRank(self, userId, seasonId, matchingTeamMode): 
        """Retrieve the current rank and MMR for a player in a specific season."""
        
        return self.__fetchData(f'rank/uid/{userId}/{seasonId}/{matchingTeamMode}')
    
    

    def getUserStats(self, userId:str, seasonId:int):
        """Get player's stats in selected season."""

        return self.__fetchData(f'user/stats/{userId}/{seasonId}')
    
    

    def getUnionTeam(self, userId:str, seasonId:int) -> dict:
        """Get player's union team in selected season."""

        return self.__fetchData(f'/v1/unionTeam/{userId}/{seasonId}')
    
    

    def getGameDetails(self, gameId:int) -> dict:
        """Get details of selected game. """

        return self.__fetchData(f'games/{gameId}')
    
    
    
    def getMetadata(self, metaType:str = 'hash'): 
        """Get meta data from selected meta type."""

        return self.__fetchData(f'data/{metaType}')
    
    
    
    def getTopRanker(self, seasonId:int, matchingTeamMode:int) -> dict:
        """
        Top rankers for a given season and team mode (global).
        Ranking is only supported for Ranked Matches.
        Currently, the only supported matchingTeamMode is 3 (Squad).
        """

        return self.__fetchData(f"rank/top/{seasonId}/{matchingTeamMode}")
    
    

    def getTopServerRanker(self, seasonId:int, matchingTeamMode:int, serverCode:int) -> dict:
        """Top rankers for a given season and team mode, segmented by server."""

        return self.__fetchData(f"rank/top/{seasonId}/{matchingTeamMode}/{serverCode if serverCode != None else ""}")
    
    
    
    def getMatchInfo(self, gameId:int):
        """Retrieve all player data for a specific match."""

        return self.__fetchData(f"games/{gameId}")
    
    
    
    def getLanguageData(self, language:str="Korean") -> str:
        """Get link to current language txt file."""

        return self.__fetchData(f"l10n/{language}")
    
    
    
    def getWeaponRoute(self, routeId:int=None) -> dict:
        """
        Fetch up to 100 of the latest recommended weapon routes.
        routeId is optional. If provided, returns a specific route.
        """
        return self.__fetchData(f"weaponRoutes/recommend/{routeId}" if routeId != None and routeId != '' else f"weaponRoutes/recommend")
    
    
    
    def __fetchData(self, url:str, request_params:dict={}, version:str=None):
        if(not self.__isValidApiKey(self.__API_KEY)): 
            raise Exception('You need API key to proceed.')

        if version is None: 
            version = self.__version

        __currentUrl:str = f'{self.__ENDPOINT}/{version}/{url}'
        
        __res:requests.Response = requests.get(__currentUrl, headers=self.__HEADER, params=request_params)
        __resJson:dict = __res.json()

        # __res.status_code can return wrong code
        # __status_code:int = int(__resJson['code']) if __res.status_code == 200 else __res.status_code

        match __res.status_code:
            #case 200: logging.info("Success")
            case 400: logging.error("Invalid request parameters")
            case 403: logging.error("Forbidden or rate-limited")
            case 404: logging.error("Resource not found")
            case 429: logging.error("Too many requests")
            case 500: logging.error("Internal server error")
            #case _:   logging.error("Unknown error")
        
        if __resJson['message'] == "Missing Authentication Token":
            __version = 'v2' if version == 'v1' else 'v1'
            return self.__fetchData(url, request_params, __version)
        else:
            __resKeys:list = list(__resJson.keys())
            __resLastKey = __resKeys[-1]
            return __resJson[__resLastKey]
        
    def __isValidApiKey(self, apiKey:str) -> bool:
        return apiKey != 'api_key_here' and apiKey != '' and apiKey != None
    
    def __init__(self, apiKey:str='api_key_here'):
        if self.__isValidApiKey(apiKey):
            self.__API_KEY = apiKey
            self.__version:str = 'v2'