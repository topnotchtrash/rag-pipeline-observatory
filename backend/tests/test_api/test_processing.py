def test_process_document(client):
    response = client.post('/api/v1/processing/process')
    assert response.status_code == 200
