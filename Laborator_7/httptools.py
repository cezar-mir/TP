
import requests

BASE = "https://httpbin.org"

PATHS = ["/get", "/redirect/2", "/delay/1", "/status/404", "/delay/5"]


def search(params):
    r = requests.get(BASE + "/get", params=params, timeout=10)
    return r.json()["args"]


def search_url(params):
    r = requests.get(BASE + "/get", params=params, timeout=10)
    return r.url

def fetch_with_agent(agent):
    r = requests.get(
        BASE + "/headers",
        headers={"User-Agent": agent},
        timeout=10
    )
    return r.json()["headers"]["User-Agent"]


def default_agent():
    r = requests.get(BASE + "/headers", timeout=10)
    return r.json()["headers"]["User-Agent"]

def post_json(data):
    r = requests.post(BASE + "/post", json=data, timeout=10)
    return r.json()["json"]


def post_form(data):
    r = requests.post(BASE + "/post", data=data, timeout=10)
    return r.json()["form"]

def describe_status(code):
    r = requests.get(BASE + f"/status/{code}", timeout=10)

    if 200 <= r.status_code < 300:
        return "succes"
    elif 400 <= r.status_code < 500:
        return "eroare client"
    elif 500 <= r.status_code < 600:
        return "eroare server"

    return "alt status"


def is_ok(code):
    try:
        r = requests.get(BASE + f"/status/{code}", timeout=10)
        r.raise_for_status()
        return True
    except requests.RequestException:
        return False

def count_redirects(n):
    r = requests.get(BASE + f"/redirect/{n}", timeout=10)
    return len(r.history)


def final_url(n):
    r = requests.get(BASE + f"/redirect/{n}", timeout=10)
    return r.url


def first_hop(n):
    r = requests.get(
        BASE + f"/redirect/{n}",
        allow_redirects=False,
        timeout=10
    )
    return r.headers["Location"]

def cookie_demo(name, value):
    with requests.Session() as s:
        s.get(BASE + "/cookies/set",
              params={name: value}, timeout=10)

        r = s.get(BASE + "/cookies", timeout=10)

        return r.json()["cookies"]


def no_session_demo(name, value):
    requests.get(BASE + "/cookies/set",
                 params={name: value}, timeout=10)

    r = requests.get(BASE + "/cookies", timeout=10)

    return r.json()["cookies"]

def report(path):
    try:
        r = requests.get(BASE + path, timeout=3)

        return {
            "status": r.status_code,
            "final_url": r.url,
            "redirects": len(r.history),
            "seconds": round(r.elapsed.total_seconds(), 2),
            "content_type": r.headers.get("Content-Type")
        }

    except requests.RequestException as e:
        return {
            "status": None,
            "error": str(e)
        }


def main():
    rezultate = []

    for path in PATHS:
        rezultat = report(path)
        rezultat["path"] = path
        rezultate.append(rezultat)

    reusite = [r for r in rezultate if r["status"] == 200]
    reusite.sort(key=lambda r: r["seconds"], reverse=True)

    for r in reusite:
        print(f"{r['path']} -> {r['status']}, {r['seconds']} secunde")

    print(f"Reusite: {len(reusite)} | Esuate: {len(rezultate) - len(reusite)}")


if __name__ == "__main__":
    main()

def check_login(user, password):
    try:
        r = requests.get(
            BASE + "/basic-auth/admin/secret",
            auth=(user, password),
            timeout=10
        )
        return r.status_code == 200

    except requests.RequestException:
        return False
