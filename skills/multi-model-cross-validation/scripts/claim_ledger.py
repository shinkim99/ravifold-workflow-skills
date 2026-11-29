"""Record explicit claims and evidence from reviewers without provider calls."""

from dataclasses import asdict, dataclass, field
import json


@dataclass(frozen=True)
class Review:
    reviewer: str
    outcome: str
    evidence: str
    source: str


@dataclass
class Claim:
    text: str
    source_stage: str
    source_model: str
    reviews: list[Review] = field(default_factory=list)

    def review(self, result):
        if result.outcome not in {'supports', 'contradicts', 'unresolved'}:
            raise ValueError('Unsupported review outcome')
        if not all((result.reviewer.strip(), result.evidence.strip(), result.source.strip())):
            raise ValueError('Reviewer, evidence and source are required')
        if any(prior.reviewer == result.reviewer for prior in self.reviews):
            raise ValueError('Review from this reviewer is already recorded')
        self.reviews.append(result)

    @property
    def status(self):
        outcomes = {review.outcome for review in self.reviews}
        if 'contradicts' in outcomes:
            return 'disputed' if 'supports' in outcomes else 'contradicted'
        if 'supports' in outcomes:
            return 'supported_by_submitted_evidence'
        return 'unresolved'

    def to_json(self):
        return json.dumps({**asdict(self), 'status': self.status}, ensure_ascii=False)

    def to_markdown(self):
        lines = [self.text, '', f'Status — {self.status}', f'Origin — {self.source_stage}, {self.source_model}', '']
        lines.extend(f'- {row.reviewer} [{row.outcome}] {row.evidence} ({row.source})' for row in self.reviews)
        return '\n'.join(lines)
