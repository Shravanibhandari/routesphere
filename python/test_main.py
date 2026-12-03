from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
def test_route():
    p={'start':{'lat':21,'lon':79},'capacity':10,'stops':[{'name':'A','lat':22,'lon':79,'weight':5}]}
    assert c.post('/optimize',json=p).status_code==200
    p['capacity']=1
    assert c.post('/optimize',json=p).status_code==422
def test_invalid():
    assert c.post('/optimize',json={'start':{'lat':100,'lon':0},'capacity':1,'stops':[]}).status_code==422
