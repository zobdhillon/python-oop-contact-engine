from collections import defaultdict

class SearchIndex:
    """Maps lowercase words to contact IDs for fast lookup."""

    def __init__(self):
        self._index = defaultdict(set)

    @staticmethod
    def _tokens(contact):
        words = contact.name.lower().split()
        if contact.email:
            words.append(contact.email.lower())
        words.append(contact.phone)
        return words

    def add(self, contact):
        for word in self._tokens(contact):
            self._index[word].add(contact.contact_id)

    def remove(self, contact):
        for word in self._tokens(contact):
            ids = self._index.get(word)
            if ids:
                ids.discard(contact.contact_id)
                if not ids:
                    del self._index[word]

    def search(self, query: str) -> set:
        query = query.strip().lower()
        if not query:
            return set()
        results = set()
        for word, ids in self._index.items():
            if word.startswith(query):
                results |= ids
        return results