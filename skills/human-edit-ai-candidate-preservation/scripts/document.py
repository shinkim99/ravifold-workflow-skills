"""A serialized in-memory document and separately retained generator results."""

from dataclasses import dataclass
from hashlib import sha256
import json
from threading import Lock


class RevisionConflict(Exception):
    pass


@dataclass(frozen=True)
class Candidate:
    based_on: str
    text: str


class Document:
    def __init__(self, text):
        self._lock = Lock()
        self._text = text
        self._candidates = []

    def _revision(self):
        return sha256(self._text.encode("utf-8")).hexdigest()

    def read(self):
        with self._lock:
            return self._text, self._revision()

    def _replace(self, expected, text):
        current = self._revision()
        if current != expected:
            raise RevisionConflict(current)
        self._text = text
        return self._revision()

    def save_edit(self, expected, text):
        with self._lock:
            return self._replace(expected, text)

    def retain_candidate(self, based_on, text):
        with self._lock:
            self._candidates.append(Candidate(based_on, text))
            return len(self._candidates) - 1

    def _candidate(self, index):
        if type(index) is not int or index < 0:
            raise IndexError("expected an issued candidate ID")
        return self._candidates[index]

    def get_candidate(self, index):
        with self._lock:
            return self._candidate(index)

    def accept_candidate(self, index, reviewed_revision):
        with self._lock:
            return self._replace(reviewed_revision, self._candidate(index).text)


def demo():
    doc = Document("initial")
    _, original = doc.read()
    human = doc.save_edit(original, "human revision")
    candidate_id = doc.retain_candidate(original, "generated draft")
    assert doc.read() == ("human revision", human)
    assert doc.get_candidate(candidate_id) == Candidate(original, "generated draft")
    for operation in (lambda: doc.save_edit(original, "old edit"),
                      lambda: doc.accept_candidate(candidate_id, original)):
        try:
            operation()
        except RevisionConflict as error:
            assert str(error) == human
        else:
            raise AssertionError("stale operation was accepted")
    accepted = doc.accept_candidate(candidate_id, human)
    assert doc.read() == ("generated draft", accepted)
    print(json.dumps({"human_edit_preserved": True, "stale_changes_rejected": 2, "candidate_applied": True}))


if __name__ == "__main__":
    demo()
