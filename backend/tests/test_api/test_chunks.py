def test_search_chunks(client):
    response = client.get('/api/v1/chunks/search/', params={'query': 'hello'})
    assert response.status_code == 200
