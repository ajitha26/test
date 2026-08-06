from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_get_all_orders():
    # TODO: Send GET /orders
    response =client.get("/orders")
    assert response.status_code ==200
    data= response.json()
    assert isinstance(data,list)
    assert len(data)>0
    

def test_get_orders_filter_by_status():
    # TODO: Send GET /orders?status=pending
    response =client.get("/orders",params={"status":"pending"})
    assert response.status_code ==200
    orders= response.json()
    assert isinstance(orders,list)
    for order in orders:
        assert order["status"].lower() =="pending"


def test_get_order_not_found():
    # TODO: Send GET /orders/invalid-id
    response =client.get("/orders/invalid-id")
    assert response.status_code ==404


def test_create_order_success():
    payload={
        "customer_name":"Charlie",
        "items":[
            {"product_id":101,"quantity":3}
        ]
    }
    response =client.get("/orders",json=payload)
    assert response.status_code ==201
    data= response.json()
    assert "order_id" in data
    assert data["customer_name"]== "Charlie"
    assert data["status"]=="pending"



def test_create_order_empty_items():
    payload={
        "customer_name":"Charlie",
        "items":[]
    }
    response =client.post("/orders",json=payload)
    assert response.status_code==422