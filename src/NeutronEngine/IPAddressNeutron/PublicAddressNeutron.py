import requests

class PublicAddressNeutron:
  
    """
    Module for public ip address
    """
    
    @staticmethod
    def get_public_ip(timeout: float) -> str:
      
        """
        Defines your public address by sending request on site https://api.ipify.org and getting answer, then return answer.
        
        Formate: IPv4
        
        Args:
          timeout (float): seconds timeout
        
        For request: need work WI-FI , if not WI-FI - won't get answer and get error 
        
        Example:
          >>> answer = PublicAddressNeutron.get_public_ip(5.0)
          >>> print(answer)
          
        Example print:
          192.0.2.125
        """
        
        try:
          return requests.get('https://api.ipify.org', timeout=timeout).text.strip()
        except Exception as e:
            return f'Error connection with site https://api.ipify.org. Try again.\nError: {e}'
        
        
        