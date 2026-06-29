from playwright.sync_api import sync_playwright


def test_get_users():

    with sync_playwright() as p:

        request = p.request.new_context()

        response = request.get(
            "https://jsonplaceholder.typicode.com/users"
        )

        print("Status Code:", response.status)
        print(response.json())

        assert response.status == 200



from playwright.sync_api import sync_playwright


def test_get_single_user():

    with sync_playwright() as p:

        request = p.request.new_context()

        response = request.get(
            "https://jsonplaceholder.typicode.com/users/1"
        )

        body = response.json()

        print(body)

        assert response.status == 200

        assert body["id"] == 1

        assert body["name"] == "Leanne Graham"



from playwright.sync_api import sync_playwright


def test_create_post():

    with sync_playwright() as p:

        request = p.request.new_context()

        response = request.post(

            "https://jsonplaceholder.typicode.com/posts",

            data={

                "title": "Playwright",

                "body": "Learning API",

                "userId": 1

            }

        )

        print(response.status)

        print(response.json())

        assert response.status == 201


    
from playwright.sync_api import sync_playwright


def test_update_post():

    with sync_playwright() as p:

        request = p.request.new_context()

        response = request.put(

            "https://jsonplaceholder.typicode.com/posts/1",

            data={

                "id": 1,

                "title": "Updated Title",

                "body": "Updated Body",

                "userId": 1

            }

        )

        print(response.status)

        print(response.json())

        assert response.status == 200



from playwright.sync_api import sync_playwright


def test_delete_post():

    with sync_playwright() as p:

        request = p.request.new_context()

        response = request.delete(

            "https://jsonplaceholder.typicode.com/posts/1"

        )

        print(response.status)

        assert response.status == 200