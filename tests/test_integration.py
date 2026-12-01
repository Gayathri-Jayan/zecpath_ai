from integration.api_specification import get_api_list

from integration.auth import authenticate


def test_api():

    apis = get_api_list()

    assert "resume_parser" in apis

    assert authenticate("zecpath_api_key") is True


if __name__ == "__main__":

    test_api()

    print("Integration tests passed")