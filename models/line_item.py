class LineItem:
    def __init__(self, key, label, description, revision_cap, is_estimate):
        self.key = key
        self.label = label
        self.description = description
        self.revision_cap = revision_cap
        self.is_estimate = is_estimate

    def get_price_range(self):
        raise NotImplementedError('Subclasses must implement get_price_range()')