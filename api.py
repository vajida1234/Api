#api
import requests
import json
from tabulate import tabulate
def define_api_interface():
    print("\n--- Defining API Interface--")
    api_url="https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=1ef6a1012b4ddcdfb84d6d8c3269e378"
    supported_methods=["GET"]
    print(f"API Endpoint: {api_url}")
    print(f"Supported Methods: {supported_methods}")
def remote_api_example():
    print("\n----Remote API Examples----")
    url_age="https://api.agify.io?name=michael"
    try:
        response=requests.get(url_age)
        response.raise_for_status()
        data=response.json()
        print("Agify API Response (Predict Age):")
        print(tabulate(data.items(),headers=["Field","Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Agify API:",e)
        
    url_crypto="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-awgD3q61ednwmFAJLtJYgwud-"
    try:
        response=requests.get(url_crypto)
        response.raise_for_status()
        crypto_data=response.json()
        print("\n Coingecko API Response (Bitcoin Price USD):")
        print(tabulate(crypto_data['bitcoin'].items(),headers=["Current","Price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Coingecko API: ",e)

    url_covid="https://disease.sh/v3/covid-19/all"
    try:
        response=requests.get(url_covid)
        response.raise_for_status()
        covid_data=response.json()
        print(f"\n Covid-19 Global Cases: {covid_data['cases']:,},Death:{covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print("Error fetching Covid-19 API: ",e)
def api_from_command_line():
    print("\n-----API from command line Example------")
    try:
        post_id=input("Enter a post ID(1-100):")
        url=f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response=requests.get(url)
        post=response.json()
        print("\nPost Details:")
        print(tabulate(post.items(),headers=['Field','Value']))
    except requests.exceptions.RequestException as e:
        print("Error fetching post:",e)
    except ValueError:
        print("Invaid input. Please enter a numeric post ID")

def api_limits_example():
    print("\n-----API Limits Example-----")
    max_requests_per_minute=5
    current_requests=3
    print(f"Max requests allowed per minute: {max_requests_per_minute}")
    if current_requests<max_requests_per_minute:
        print("You can make more requests")
    else:
        print("Request limit reached. Please wait.")
def api_for_js_spa():
    print("\n----API in javascript SPA-----")
    example_js_code="""
    fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-uBYea4FC1r4w4FRwsYX2W6um')
    .then(response => response.json())
    .then(data => console.log('Bitcoin Price USD:',data))
    .catch(error => console.(error));"""
    print("Example JS code to fetch API data in SPA:\n",example_js_code)
def api_on_action_js_spa():
    print("\n---API on Action:JavaScript SPA Demo---")
    html_content="""
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin Price in USD(via API)</h2>
    <div id="price">Loading....</div>
    <script>
    //Fetch Bitcoin price from Coingecko API
    fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-PonfJFNKFkQVY3xoq6upWCVJ')
    .then(response => response.json())
    .then(data=>{
        document.getElementById('price').innerText='Bitcoin Price USD:'+data.bitcoin.used;})
    .catch(error=>{
        document.getElementById('price').innerText='Error fetching data';
        console.error(error);
        });
    </script>
</body>
</html>
"""
    file_name="spa_api_demo.html"
    with open(file_name,"w") as f:
        f.write(html_content)
    print(f"SPA demo HTML file created:{file_name}")
    print("Open this file in a browser to see live API data in action")

if __name__=="__main__":
    print("\n===== ENHANCED REAL-TIME  API INTEGRATION IN PYTHON DEMO====")
    define_api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()
    print("\n==== Demo Completed======")