from http import HTTPStatus


def test_root(client):  # Arrange que é o parametro client

    response = client.get('/')  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {'message': 'Welcome to Fast Zero!'}  # Assert


def test_creat_user(client):  # Arrange que é o parametro client

    response = client.post(  # Act
        '/users/',
        json={
            'username': 'testuser',
            'email': 'testuser@example.com',
            'password': 'password123',
        },
    )

    assert response.status_code == HTTPStatus.CREATED  # Assert
    assert response.json() == {  # Assert
        'id': 1,
        'username': 'testuser',
        'email': 'testuser@example.com',
    }


def test_list_users(client):  # Arrange que é o parametro client

    response = client.get('/users/')  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {  # Assert
        'users': [
            {
                'id': 1,
                'username': 'testuser',
                'email': 'testuser@example.com',
            }
        ]
    }


def test_get_user(client):
    response = client.get('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'testuser',
        'email': 'testuser@example.com',
    }


def test_get_user_not_found(client):
    response = client.get('/users/999')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'username': 'updateduser',
            'email': 'updateduser@example.com',
            'password': 'newpassword123',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'updateduser',
        'email': 'updateduser@example.com',
    }


def test_update_user_not_found(client):
    response = client.put(
        '/users/999',
        json={
            'username': 'updateduser',
            'email': 'updateduser@example.com',
            'password': 'newpassword123',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_delete_user(client):
    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.NO_CONTENT

    # Verify that the user is deleted
    verify_user = client.get('/users/1')
    assert verify_user.status_code == HTTPStatus.NOT_FOUND


def test_delete_user_not_found(client):
    response = client.delete('/users/999')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}
