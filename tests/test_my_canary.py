from lab.canary import StickyRouter


def test_existing_session_keeps_cohort_when_percentage_increases():
    router = StickyRouter()
    session = next(f"ticket-{i}" for i in range(100) if 5 <= router.bucket(f"ticket-{i}") < 50)
    router.set_percent(5)
    assert router.assign(session) == "stable"

    router.set_percent(50)
    for _ in range(10):
        assert router.assign(session) == "stable"

    router.end_session(session)
    assert router.assign(session) == "canary"


def test_abort_drains_existing_canaries_and_routes_new_sessions_to_stable():
    router = StickyRouter()
    router.set_percent(100)
    assert router.assign("ticket-b") == "canary"
    assert router.assign("ticket-a") == "canary"

    assert router.abort() == ["ticket-a", "ticket-b"]
    assert router.aborted and router.canary_percent == 0
    router.set_percent(100)
    assert router.assign("ticket-c") == "stable"
    assert router.assign("ticket-a") == "canary"

    router.end_session("ticket-a")
    assert router.abort() == ["ticket-b"]
