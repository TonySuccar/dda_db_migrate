"""
Migration script to transfer data from SQLite to PostgreSQL
Run this after:
1. Installing dependencies: pip install -r requirements.txt
2. Creating PostgreSQL database
3. Updating .env with PostgreSQL connection string
"""

import os
import sqlite3
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import (
    Base, ISOStandard, Entity, EntityISOAssignment, Department, ISOClause,
    ComplianceStatus, CAPA, Finding, Risk, Task, EvidenceFile,
    KPISnapshot, AIInsight, AuditProgram, NCTrend, ChatHistory,
    ORIComponentMapping
)
from datetime import datetime
from dotenv import load_dotenv

# Set UTF-8 encoding for console output on Windows
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer, errors="replace")

# Load environment variables from .env
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

# SQLite connection
SQLITE_DB = "dda_iso_workforce.db"

def convert_date(date_str):
    """Convert date string to date object"""
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    except:
        return None

def convert_datetime(dt_str):
    """Convert datetime string to datetime object"""
    if not dt_str:
        return None
    try:
        return datetime.strptime(dt_str, '%Y-%m-%d %H:%M:%S')
    except:
        try:
            return datetime.strptime(dt_str, '%Y-%m-%d')
        except:
            return None

def convert_bool(val):
    """Convert integer to boolean"""
    return bool(val) if val is not None else None

def migrate_data():
    print("=" * 80)
    print("MIGRATING DATA FROM SQLITE TO POSTGRESQL")
    print("=" * 80)

    # Connect to SQLite
    sqlite_conn = sqlite3.connect(SQLITE_DB)
    sqlite_cursor = sqlite_conn.cursor()

    # Connect to PostgreSQL
    pg_engine = create_engine(DATABASE_URL)

    # Drop all tables and recreate
    print("\n[1/19] Dropping existing tables...")
    # Use CASCADE to drop tables with foreign key dependencies
    with pg_engine.begin() as conn:
        # Drop all tables using raw SQL with CASCADE
        conn.exec_driver_sql("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")

    print("[2/19] Creating new tables...")
    Base.metadata.create_all(bind=pg_engine)

    # Create session
    Session = sessionmaker(bind=pg_engine)
    session = Session()

    try:
        # 1. Migrate ISO Standards
        print("\n[3/19] Migrating ISO Standards...")
        sqlite_cursor.execute("SELECT * FROM iso_standards")
        for row in sqlite_cursor.fetchall():
            iso = ISOStandard(
                id=row[0],
                name=row[1],
                full_name=row[2],
                version=row[3],
                color=row[4],
                active=convert_bool(row[5]),
                created_at=convert_datetime(row[6])
            )
            session.add(iso)
        session.commit()
        count = session.query(ISOStandard).count()
        print(f"   ✓ Migrated {count} ISO standards")

        # 2. Migrate Entities
        print("[4/19] Migrating Entities...")
        sqlite_cursor.execute("SELECT * FROM entities")
        for row in sqlite_cursor.fetchall():
            entity = Entity(
                id=row[0],
                code=row[1],
                name=row[2],
                active=convert_bool(row[3]),
                created_at=convert_datetime(row[4])
            )
            session.add(entity)
        session.commit()
        count = session.query(Entity).count()
        print(f"   ✓ Migrated {count} entities")

        # 3. Migrate Entity ISO Assignments
        print("[5/19] Migrating Entity ISO Assignments...")
        sqlite_cursor.execute("SELECT * FROM entity_iso_assignments")
        for row in sqlite_cursor.fetchall():
            assignment = EntityISOAssignment(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                assigned_date=convert_date(row[3]),
                target_certification_date=convert_date(row[4]),
                status=row[5],
                created_at=convert_datetime(row[6])
            )
            session.add(assignment)
        session.commit()
        count = session.query(EntityISOAssignment).count()
        print(f"   ✓ Migrated {count} assignments")

        # 4. Migrate Departments
        print("[6/19] Migrating Departments...")
        sqlite_cursor.execute("SELECT * FROM departments")
        for row in sqlite_cursor.fetchall():
            dept = Department(
                id=row[0],
                entity_id=row[1],
                code=row[2],
                name=row[3],
                active=convert_bool(row[4]),
                created_at=convert_datetime(row[5])
            )
            session.add(dept)
        session.commit()
        count = session.query(Department).count()
        print(f"   ✓ Migrated {count} departments")

        # 5. Migrate ISO Clauses
        print("[7/19] Migrating ISO Clauses...")
        sqlite_cursor.execute("SELECT * FROM iso_clauses")
        for row in sqlite_cursor.fetchall():
            clause = ISOClause(
                id=row[0],
                iso_id=row[1],
                clause_number=row[2],
                title=row[3],
                requirement=row[4],
                category=row[5],
                parent_clause=row[6],
                department=row[7],
                owner=row[8],
                expected_evidence=row[9],
                rationale=row[10],
                verification_criteria=row[11],
                dda_systems=row[12],
                created_at=convert_datetime(row[13])
            )
            session.add(clause)
        session.commit()
        count = session.query(ISOClause).count()
        print(f"   ✓ Migrated {count} ISO clauses")

        # 6. Migrate Compliance Status
        print("[8/19] Migrating Compliance Status...")
        sqlite_cursor.execute("SELECT * FROM compliance_status")
        for row in sqlite_cursor.fetchall():
            compliance = ComplianceStatus(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                clause_id=row[3],
                department_id=row[4],
                status=row[5],
                last_audit_date=convert_date(row[6]),
                next_audit_date=convert_date(row[7]),
                evidence_url=row[8],
                notes=row[9],
                auditor=row[10],
                insight=row[11],
                recommendation=row[12],
                updated_by=row[13],
                updated_at=convert_datetime(row[14]),
                owner=row[15],
                rationale=row[16],
                verification_criteria=row[17],
                expected_evidence=row[18],
                data_source=row[19],
                notes_ar=row[20],
                evidence_url_ar=row[21]
            )
            session.add(compliance)
        session.commit()
        count = session.query(ComplianceStatus).count()
        print(f"   ✓ Migrated {count} compliance statuses")

        # 7. Migrate CAPAs
        print("[9/19] Migrating CAPAs...")
        sqlite_cursor.execute("SELECT * FROM capas")
        for row in sqlite_cursor.fetchall():
            capa = CAPA(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                clause_id=row[3],
                title=row[4],
                description=row[5],
                severity=row[6],
                owner=row[7],
                department_id=row[8],
                root_cause=row[9],
                corrective_action=row[10],
                preventive_action=row[11],
                created_date=convert_date(row[12]),
                due_date=convert_date(row[13]),
                closed_date=convert_date(row[14]),
                closed_by=row[15],
                status=row[16],
                created_at=convert_datetime(row[17]),
                updated_at=convert_datetime(row[18])
            )
            session.add(capa)
        session.commit()
        count = session.query(CAPA).count()
        print(f"   ✓ Migrated {count} CAPAs")

        # 8. Migrate Audit Programs (must be before Findings due to FK)
        print("[10/19] Migrating Audit Programs...")
        sqlite_cursor.execute("SELECT * FROM audit_programs")
        for row in sqlite_cursor.fetchall():
            audit = AuditProgram(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                audit_type=row[3],
                scheduled_date=convert_date(row[4]),
                completed_date=convert_date(row[5]),
                auditor=row[6],
                status=row[7],
                result=row[8],
                created_at=convert_datetime(row[9])
            )
            session.add(audit)
        session.commit()
        count = session.query(AuditProgram).count()
        print(f"   ✓ Migrated {count} audit programs")

        # 9. Migrate Findings
        print("[11/19] Migrating Findings...")
        sqlite_cursor.execute("SELECT * FROM findings")
        for row in sqlite_cursor.fetchall():
            finding = Finding(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                clause_id=row[3],
                department_id=row[4],
                audit_id=row[5],
                title=row[6],
                description=row[7],
                severity=row[8],
                owner=row[9],
                auditor=row[10],
                raised_date=convert_date(row[11]),
                due_date=convert_date(row[12]),
                closed_date=convert_date(row[13]),
                closed_by=row[14],
                status=row[15],
                evidence=row[16],
                recommendation=row[17],
                resolution=row[18],
                created_at=convert_datetime(row[19]),
                updated_at=convert_datetime(row[20])
            )
            session.add(finding)
        session.commit()
        count = session.query(Finding).count()
        print(f"   ✓ Migrated {count} findings")

        # 10. Migrate Risks
        print("[12/19] Migrating Risks...")
        sqlite_cursor.execute("SELECT * FROM risks")
        for row in sqlite_cursor.fetchall():
            risk = Risk(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                title=row[3],
                description=row[4],
                category=row[5],
                likelihood=row[6],
                impact=row[7],
                owner=row[8],
                mitigation=row[9],
                status=row[10],
                created_at=convert_datetime(row[11]),
                updated_at=convert_datetime(row[12])
            )
            session.add(risk)
        session.commit()
        count = session.query(Risk).count()
        print(f"   ✓ Migrated {count} risks")

        # 11. Migrate Tasks
        print("[13/19] Migrating Tasks...")
        sqlite_cursor.execute("SELECT * FROM tasks")
        for row in sqlite_cursor.fetchall():
            task = Task(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                title=row[3],
                description=row[4],
                assigned_to=row[5],
                department_id=row[6],
                priority=row[7],
                due_date=convert_date(row[8]),
                completed_date=convert_date(row[9]),
                completed_by=row[10],
                status=row[11],
                related_capa_id=row[12],
                related_finding_id=row[13],
                created_at=convert_datetime(row[14]),
                updated_at=convert_datetime(row[15])
            )
            session.add(task)
        session.commit()
        count = session.query(Task).count()
        print(f"   ✓ Migrated {count} tasks")

        # 12. Migrate Evidence Files
        print("[14/19] Migrating Evidence Files...")
        sqlite_cursor.execute("SELECT * FROM evidence_files")
        for row in sqlite_cursor.fetchall():
            evidence = EvidenceFile(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                clause_id=row[3],
                file_name=row[4],
                file_path=row[5],
                file_type=row[6],
                uploaded_by=row[7],
                uploaded_at=convert_datetime(row[8]),
                related_to_type=row[9],
                related_to_id=row[10]
            )
            session.add(evidence)
        session.commit()
        count = session.query(EvidenceFile).count()
        print(f"   ✓ Migrated {count} evidence files")

        # 13. Migrate KPI Snapshots
        print("[15/19] Migrating KPI Snapshots...")
        sqlite_cursor.execute("SELECT * FROM kpi_snapshots")
        for row in sqlite_cursor.fetchall():
            kpi = KPISnapshot(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                snapshot_date=convert_date(row[3]),
                readiness_percentage=row[4],
                open_findings=row[5],
                closed_findings=row[6],
                open_capas=row[7],
                closed_capas=row[8],
                avg_capa_closure_days=row[9],
                compliance_rate=row[10],
                created_at=convert_datetime(row[11])
            )
            session.add(kpi)
        session.commit()
        count = session.query(KPISnapshot).count()
        print(f"   ✓ Migrated {count} KPI snapshots")

        # 14. Migrate AI Insights
        print("[16/19] Migrating AI Insights...")
        sqlite_cursor.execute("SELECT * FROM ai_insights")
        for row in sqlite_cursor.fetchall():
            insight = AIInsight(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                insight_type=row[3],
                severity=row[4],
                title=row[5],
                description=row[6],
                confidence_score=row[7],
                generated_at=convert_datetime(row[8]),
                expires_at=convert_datetime(row[9]),
                acknowledged=convert_bool(row[10])
            )
            session.add(insight)
        session.commit()
        count = session.query(AIInsight).count()
        print(f"   ✓ Migrated {count} AI insights")

        # 15. Migrate NC Trends
        print("[17/19] Migrating NC Trends...")
        sqlite_cursor.execute("SELECT * FROM nc_trends")
        for row in sqlite_cursor.fetchall():
            trend = NCTrend(
                id=row[0],
                entity_id=row[1],
                iso_id=row[2],
                month=row[3],
                opened_count=row[4],
                closed_count=row[5],
                avg_resolution_days=row[6],
                critical_count=row[7],
                high_count=row[8],
                medium_count=row[9],
                low_count=row[10],
                created_at=convert_datetime(row[11])
            )
            session.add(trend)
        session.commit()
        count = session.query(NCTrend).count()
        print(f"   ✓ Migrated {count} NC trends")

        # 16. Migrate Chat History
        print("[18/19] Migrating Chat History...")
        sqlite_cursor.execute("SELECT * FROM chat_history")
        for row in sqlite_cursor.fetchall():
            chat = ChatHistory(
                id=row[0],
                user_id=row[1],
                entity_id=row[2],
                message=row[3],
                response=row[4],
                context_iso=row[5],
                created_at=convert_datetime(row[6])
            )
            session.add(chat)
        session.commit()
        count = session.query(ChatHistory).count()
        print(f"   ✓ Migrated {count} chat history entries")

        # 17. Migrate ORI Component Mapping
        print("[19/19] Migrating ORI Component Mapping...")
        sqlite_cursor.execute("SELECT * FROM ori_component_mapping")
        for row in sqlite_cursor.fetchall():
            ori = ORIComponentMapping(
                id=row[0],
                category=row[1],
                ori_component=row[2],
                description=row[3],
                created_at=convert_datetime(row[4])
            )
            session.add(ori)
        session.commit()
        count = session.query(ORIComponentMapping).count()
        print(f"   ✓ Migrated {count} ORI component mappings")

        print("\n" + "=" * 80)
        print("MIGRATION COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        print("\nSummary:")
        print(f"  • ISO Standards: {session.query(ISOStandard).count()}")
        print(f"  • Entities: {session.query(Entity).count()}")
        print(f"  • Entity-ISO Assignments: {session.query(EntityISOAssignment).count()}")
        print(f"  • Departments: {session.query(Department).count()}")
        print(f"  • ISO Clauses: {session.query(ISOClause).count()}")
        print(f"  • Compliance Statuses: {session.query(ComplianceStatus).count()}")
        print(f"  • CAPAs: {session.query(CAPA).count()}")
        print(f"  • Findings: {session.query(Finding).count()}")
        print(f"  • Risks: {session.query(Risk).count()}")
        print(f"  • Tasks: {session.query(Task).count()}")
        print(f"  • Evidence Files: {session.query(EvidenceFile).count()}")
        print(f"  • KPI Snapshots: {session.query(KPISnapshot).count()}")
        print(f"  • AI Insights: {session.query(AIInsight).count()}")
        print(f"  • Audit Programs: {session.query(AuditProgram).count()}")
        print(f"  • NC Trends: {session.query(NCTrend).count()}")
        print(f"  • Chat History: {session.query(ChatHistory).count()}")
        print(f"  • ORI Mappings: {session.query(ORIComponentMapping).count()}")

    except Exception as e:
        print(f"\n❌ ERROR during migration: {e}")
        session.rollback()
        import traceback
        traceback.print_exc()
        sys.exit(1)

    finally:
        session.close()
        sqlite_conn.close()

if __name__ == "__main__":
    migrate_data()
