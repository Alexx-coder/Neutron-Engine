import requests

class MetaPublicAddressNeutron:
    
    """
    Module for meta information about public ip address
    """
    
    @staticmethod
    def get_meta_public_ip(timeout: float) -> dict:
        
        """
        Return meta information about public ip address: address, country, city, provider, coordinates.
        
        For getting meta information we are using site http://ip-api.com/json/
        
        Args:
          timeout (float): seconds timeout
          
        For request: need work WI-FI , if not WI-FI - won't get answer and get error 
        
        Example:
          >>> answer = MetaPublicAddressNeutron.get_meta_public_ip(5.0)
          >>> print(answer)

        
        """
        
        try:
            r = requests.get('http://ip-api.com/json/', timeout=timeout)
            data = r.json()
            if data.get('status') == 'success':
                return {'ip': data['query'],
                       'country': data['country'],
                       'city': data['city'],
                       'isp': data['isp'],
                       'lat': data['lat'],
                       'lon': data['lon']}
            
            else:
                return None
                
        except Exception as e:
            return f'Error connection with site http://ip-api.com/json/. Try again.\nError: {e}'
        
        
