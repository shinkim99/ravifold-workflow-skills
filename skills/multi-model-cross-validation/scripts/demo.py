"""Exercise explicit conflicting evidence without model requests."""

from claim_ledger import Claim, Review

claim = Claim('Three of four synthetic specimens met the tolerance.', 'draft', 'offline-example')
claim.review(Review('reviewer-a', 'supports', 'Three recorded values pass.', 'Fixture A'))
assert claim.status == 'supported_by_submitted_evidence'
claim.review(Review('reviewer-b', 'contradicts', 'One value was flagged as invalid.', 'Fixture B'))
assert claim.status == 'disputed'
assert 'Fixture B' in claim.to_json()
print(claim.to_markdown())
