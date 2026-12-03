from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
def test_capacity():
    assert c.post('/optimize',json={'start':{'lat':21,'lon':79},'capacity':1,'stops':[{'name':'A','lat':19,'lon':73,'weight':2}]}).status_code==422
def test_window():
    assert c.post('/optimize',json={'start':{'lat':21,'lon':79},'capacity':10,'stops':[{'name':'A','lat':19,'lon':73,'weight':2,'latest':1}]}).status_code==422
def test_coordinates():
    assert c.post('/eta',json={'start':{'lat':100,'lon':79},'end':{'lat':19,'lon':73}}).status_code==422
