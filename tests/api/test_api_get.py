def test_api_get(playwright):
    request = playwright.request.new_context(
        extra_http_headers={
            "Accept": "application/json",
            "Authorization":"Bearer YOUR_ACCESS_TOKEN",
            "X-api-key":"reqres-free-v1"
        }
    ) 
    response = request.get("https://reqres.in/api/users?page=2")
        # "https://jsonplaceholder.typicode.com/posts/1",
        #                    headers={"Accept": "application/json"}
    assert response.status == 200
    json_response = response.json()
    print(json_response)
    assert json_response["data"][3]["first_name"] == "Byron"
    assert json_response["data"][1]["first_name"] == "Lindsay"
    assert json_response["data"][4]["first_name"] == "George"
    # assert json_response["userId"] == 1

    request.dispose()
    print("API GET request test completed successfully.")