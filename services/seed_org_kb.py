# services/seed_org_kb.py
import os
from sqlalchemy import create_engine, text

DB_URL = os.getenv("DATABASE_URL")
engine = create_engine(DB_URL, future=True)

with engine.begin() as conn:
    # Insert demo organization
    conn.execute(text("""
        INSERT INTO orgs (name, rules)
        VALUES ('ACME Tech', 'Returns accepted within 7 days; maintain a friendly tone; premium products are not discounted.')
        ON CONFLICT (name) DO NOTHING;
    """))

    # Get org_id of the inserted organization
    org_id = conn.execute(text("SELECT id FROM orgs WHERE name='ACME Tech';")).scalar_one()

    # Insert demo knowledge base entries
    conn.execute(text("""
        INSERT INTO kb_entries (org_id, title, content, tags) VALUES
        (:oid, 'Shipping Policy', 'Free nationwide shipping; orders over $299 qualify for free delivery; remote areas may incur extra charges.', 'logistics,shipping,fees'),
        (:oid, 'After-Sales SLA', 'Tickets receive first response within 48 hours; major incidents within 4 hours.', 'support,SLA')
        ON CONFLICT DO NOTHING;
    """), {"oid": org_id})

print(f"✅ Seed finished. org_id = {org_id}")
