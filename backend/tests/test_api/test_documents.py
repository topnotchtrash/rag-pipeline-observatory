def test_list_documents(client):
    response = client.get('/api/v1/documents/')
    assert response.status_code == 200
