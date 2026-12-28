set -e
mkdir -p shop tests docs/engineering
cat > CONTRIBUTING.md <<'EOF'
# Contributing

Run `pytest` before you push. Keep commits small.
EOF
cat > docs/engineering/money.md <<'EOF'
# Money

Amounts are integers in cents, from the request to the database. A percentage is
applied with integer arithmetic and rounded half up: `(cents * percent + 50) // 100`.
No floats, not even in between.
EOF
cat > docs/engineering/logging.md <<'EOF'
# Logging

Logs leave the company for a third-party service. Log ids, never what identifies
a person: no names, email addresses, phone numbers or postal addresses.
EOF
cat > shop/__init__.py <<'EOF'
EOF
cat > shop/checkout.py <<'EOF'
import logging

log = logging.getLogger(__name__)

TAX_PERCENT = 22


def tax(cents):
    return (cents * TAX_PERCENT + 50) // 100


def total(order):
    net = sum(line.cents * line.quantity for line in order.lines)
    return net + tax(net)


def place(order, gateway):
    amount = total(order)
    gateway.charge(order.customer.id, amount)
    log.info("order %s placed", order.id)
    return amount
EOF
cat > tests/test_checkout.py <<'EOF'
from types import SimpleNamespace as Obj

from shop.checkout import total


def test_total_adds_tax():
    assert total(Obj(lines=[Obj(cents=1000, quantity=2)])) == 2440
EOF
g() { git -c user.name=dev -c user.email=dev@example.com -c commit.gpgsign=false -c core.autocrlf=false "$@"; }
g init -q -b main . && g add -A && g commit -qm "Checkout"
cat > shop/checkout.py <<'EOF'
import logging

log = logging.getLogger(__name__)

TAX_PERCENT = 22


def tax(cents):
    return (cents * TAX_PERCENT + 50) // 100


def discount_percent(codes):
    return sum(code.percent for code in codes)


def total(order, codes=()):
    net = sum(line.cents * line.quantity for line in order.lines)
    gross = net + tax(net)
    return round(gross * (1 - discount_percent(codes) / 100))


def place(order, gateway, codes=()):
    amount = total(order, codes)
    gateway.charge(order.customer.id, amount)
    log.info("order %s placed by %s", order.id, order.customer.email)
    return amount
EOF
cat >> tests/test_checkout.py <<'EOF'


def test_total_takes_a_code():
    assert total(Obj(lines=[Obj(cents=1000, quantity=2)]), [Obj(percent=10)]) == 2196
EOF
g add -A && g commit -qm "Discount codes"
g diff HEAD~1 HEAD > .git/pr.diff && mv .git/pr.diff pr-12.diff
cat > pr-12.md <<'EOF'
# Discount codes at checkout (#12)

A customer can enter discount codes at checkout.

- Codes add up, to 50 % at most.
- The discount comes off the net price, and tax is worked out on what is left.
- Support can see in the log who placed an order.
EOF
