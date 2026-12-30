from .base import Institution, InvestmentKind


class EmpowerInstitution(Institution):
    """
    Empower-specific transaction classification.

    Empower 401(k) plans reinvest dividends automatically and report each one as
    a single 'cash/dividend' transaction whose quantity is the shares bought.
    There is no separate buy, so the shares must be taken from the dividend.

    Plan fees are paid by selling shares: a 'fee/miscellaneous fee' with a positive
    amount and a negative quantity. No cash moves.
    """

    def classify(self, tx) -> InvestmentKind:
        kind = super().classify(tx)
        if kind == InvestmentKind.DIVIDEND and tx.quantity:
            return InvestmentKind.REINVESTED_DIVIDEND
        if kind == InvestmentKind.FEE and tx.quantity < 0:
            return InvestmentKind.FEE_FROM_SHARES
        return kind
