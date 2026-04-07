from flask import Flask
import requests

app = Flask(__name__)

url = "https://www.amis-du-cinema.com/"
url_chantecler = "https://www.amis-du-cinema.com/horaires/?date=20260407"
request = requests.get(url)

print('status code:', request.status_code)
print('text content:', request.text)
print('---')
print('chantecler status code:', requests.get(url_chantecler).status_code)
print('chantecler text content:', requests.get(url_chantecler).text)
print('---')


@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'

@app.route('/home-request')
def home_request():
    return request.text


if __name__ == '__main__':
    app.run()
