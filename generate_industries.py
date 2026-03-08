#!/usr/bin/env python3
"""Generate industry-specific pages for BCS website."""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from templates import slugify, page_template, l1_landing, detail_page, write_page


def generate():
    """Generate all industry pages."""

    # =====================================================
    # INDUSTRIES DATA
    # =====================================================

    INDUSTRIES = [
        {
            "name": "Manufacturing",
            "desc_short": "Intelligent factory orchestration driving near-zero touch operations across shop floor, supply chain, and enterprise systems.",
            "description": "Manufacturing enterprises face relentless pressure to reduce cycle times, improve yield, and respond to volatile demand signals. BCS brings agentic orchestration to the factory floor, connecting SAP S/4HANA, MES platforms, and IoT infrastructure through Symphony-driven automation. Unlike traditional system integrators who deliver static implementations, BCS embeds tri-modal intelligence — deterministic rules, predictive models, and autonomous agents — into every layer of manufacturing operations, achieving orchestration density that transforms plant productivity.",
            "features": [
                {"title": "Symphony Production Orchestration", "desc": "Agentic workflows connecting SAP PP/QM, MES, and IoT sensors for autonomous production scheduling, quality gating, and predictive maintenance triggers — reducing manual interventions toward near-zero touch operations."},
                {"title": "deKorvai Supply Chain Data Quality", "desc": "Continuous master data validation across material masters, BOMs, and vendor records. Automated data scrambling for non-production environments ensures compliance while maintaining testing fidelity."},
                {"title": "Anugal Shop Floor Access Governance", "desc": "Role-based access provisioning across SAP, MES, and SCADA systems with automated SoD conflict detection — ensuring compliance without slowing down plant operations."},
                {"title": "Predictive Demand & Inventory Intelligence", "desc": "AI-driven demand sensing integrated with SAP IBP and S/4HANA, enabling agile production planning with real-time inventory optimization across multi-plant networks."},
            ],
            "why_bcs": [
                "Agentic orchestration platform — not just consultants — embedding autonomous workflows directly into manufacturing systems",
                "Tri-modal intelligence (rules + ML + agents) driving orchestration density across SAP, MES, and IoT layers",
                "Symphony-powered near-zero touch operations reducing manual interventions by up to 70%",
                "Deep SAP S/4HANA manufacturing expertise across 60+ enterprise deployments",
                "deKorvai ensuring master data integrity across complex multi-plant material and BOM hierarchies",
            ],
            "keywords": "manufacturing digital transformation, smart factory orchestration, sap manufacturing solutions, industry 4.0 consulting",
        },
        {
            "name": "Consumer Packaged Goods (CPG)",
            "desc_short": "End-to-end agentic orchestration from demand signal to shelf, unifying trade, supply chain, and consumer analytics.",
            "description": "CPG enterprises operate in a world of razor-thin margins, complex trade ecosystems, and rapidly shifting consumer preferences. BCS transforms CPG operations through agentic orchestration that connects SAP S/4HANA, Salesforce Consumer Goods Cloud, and deKorvai-validated data pipelines into a unified operating model. Our approach goes beyond traditional SI project delivery — we deploy Symphony-driven autonomous workflows that continuously optimize trade promotion execution, demand forecasting, and distributor management, creating orchestration density that traditional integrators simply cannot match.",
            "features": [
                {"title": "Symphony Trade Promotion Orchestration", "desc": "Autonomous trade promotion management connecting SAP TPM, Salesforce CG Cloud, and retail analytics. Agentic workflows handle fund allocation, deduction matching, and ROI analysis with minimal human intervention."},
                {"title": "deKorvai Product Data Governance", "desc": "Continuous validation and enrichment of product masters, pricing hierarchies, and retailer-specific attributes. Automated ETL pipelines ensure GDSN-compliant product data syndication across all channels."},
                {"title": "Demand-Supply Synchronization", "desc": "AI-powered demand sensing integrated with SAP IBP and external POS data streams, enabling real-time production and distribution adjustments across the CPG value chain."},
                {"title": "Consumer 360 Intelligence", "desc": "Salesforce Data Cloud integration unifying shopper, loyalty, and social data for predictive segmentation and personalized engagement at scale."},
            ],
            "why_bcs": [
                "Orchestration platforms, not project-based consulting — Symphony embeds autonomous workflows into CPG operations permanently",
                "Tri-modal intelligence driving near-zero touch trade promotion management and deduction resolution",
                "deKorvai ensuring product data integrity across SAP, retail portals, and GDSN syndication networks",
                "Proven SAP and Salesforce dual-stack expertise purpose-built for CPG value chains",
                "Measurable outcomes: 40%+ reduction in trade deduction cycle time, 25%+ forecast accuracy improvement",
            ],
            "keywords": "cpg digital transformation, consumer goods technology, trade promotion management, sap cpg solutions",
        },
        {
            "name": "Energy & Utilities",
            "desc_short": "Agentic orchestration for grid operations, asset management, and regulatory compliance across the energy value chain.",
            "description": "Energy and utilities companies face a unique convergence of challenges: aging infrastructure, decarbonization mandates, distributed generation, and evolving regulatory frameworks. BCS delivers agentic orchestration that connects SAP for Utilities, SCADA/OT systems, and workforce management into autonomous operational workflows. Through Symphony-driven tri-modal intelligence, we enable near-zero touch grid operations, predictive asset management, and automated regulatory reporting — moving utilities beyond the limitations of traditional SI engagements toward continuous, platform-driven operational excellence.",
            "features": [
                {"title": "Symphony Grid Operations Orchestration", "desc": "Autonomous workflow management across meter-to-cash, outage response, and demand-response programs. Agentic processes coordinate SAP IS-U, OMS, and field dispatch with minimal human touchpoints."},
                {"title": "deKorvai Regulatory Data Assurance", "desc": "Continuous validation of meter data, rate structures, and customer records against regulatory requirements. Automated data scrambling protects customer PII in testing and analytics environments."},
                {"title": "Anugal Critical Infrastructure Access Control", "desc": "Identity governance across IT/OT convergence points — SAP, SCADA, and grid management systems — with automated compliance certification for NERC CIP and similar frameworks."},
                {"title": "Predictive Asset Intelligence", "desc": "AI-driven asset health monitoring integrated with SAP PM and IoT sensor networks, enabling condition-based maintenance that reduces unplanned outages and extends asset lifecycle."},
            ],
            "why_bcs": [
                "Agentic System Integrator delivering orchestration platforms — not one-time project implementations",
                "Symphony-powered near-zero touch operations across meter-to-cash and outage management workflows",
                "Tri-modal intelligence (deterministic + predictive + autonomous) purpose-built for utility operations complexity",
                "Anugal identity governance securing IT/OT convergence with NERC CIP-ready access controls",
                "deKorvai ensuring data quality across millions of meter records, rate tables, and regulatory submissions",
            ],
            "keywords": "energy digital transformation, utility technology modernization, smart grid orchestration, sap utilities solutions",
        },
        {
            "name": "Healthcare",
            "desc_short": "Intelligent orchestration connecting clinical, operational, and financial systems for better patient outcomes and compliance.",
            "description": "Healthcare organizations must balance clinical excellence, operational efficiency, and stringent regulatory compliance — all while managing escalating costs and workforce shortages. BCS delivers agentic orchestration that connects EHR systems, SAP for Healthcare, and revenue cycle platforms through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch claims processing, automated compliance monitoring, and predictive resource allocation, positioning healthcare enterprises for outcomes-driven transformation rather than perpetual consulting engagements.",
            "features": [
                {"title": "Symphony Revenue Cycle Orchestration", "desc": "Autonomous claims management connecting EHR, SAP, and payer systems. Agentic workflows handle eligibility verification, coding validation, denial management, and payment posting with minimal manual intervention."},
                {"title": "deKorvai Clinical Data Quality", "desc": "Continuous validation of patient demographics, clinical codes, and billing records across disparate systems. Automated PHI scrambling ensures HIPAA-compliant test data for development and analytics."},
                {"title": "Anugal Healthcare Identity Governance", "desc": "Role-based access provisioning across EHR, SAP, and clinical applications with HIPAA-aligned access reviews, emergency access protocols, and automated audit trail generation."},
                {"title": "Predictive Operations Intelligence", "desc": "AI-driven capacity planning, patient flow optimization, and supply chain forecasting integrated with SAP MM and hospital information systems for proactive resource management."},
            ],
            "why_bcs": [
                "Agentic orchestration platform reducing revenue cycle touchpoints by up to 60% through Symphony automation",
                "HIPAA-compliant data governance with deKorvai PHI scrambling and Anugal access controls",
                "Tri-modal intelligence enabling predictive patient flow management and proactive compliance monitoring",
                "Deep SAP for Healthcare expertise combined with EHR integration capabilities",
                "Near-zero touch claims processing reducing denial rates and accelerating cash collections",
            ],
            "keywords": "healthcare digital transformation, revenue cycle automation, hipaa compliant systems, sap healthcare solutions",
        },
        {
            "name": "Retail",
            "desc_short": "Unified commerce orchestration connecting stores, digital channels, and supply chain for agile, data-driven retail operations.",
            "description": "Retailers must deliver seamless omnichannel experiences while managing complex supply chains, shrinking margins, and rapidly evolving consumer expectations. BCS transforms retail operations through agentic orchestration that connects SAP S/4HANA Retail, Salesforce Commerce Cloud, and point-of-sale systems into autonomous operational workflows. Through Symphony-driven tri-modal intelligence, we enable near-zero touch inventory management, dynamic pricing orchestration, and personalized customer engagement — delivering the orchestration density that traditional SIs cannot achieve with project-based consulting models.",
            "features": [
                {"title": "Symphony Omnichannel Orchestration", "desc": "Autonomous order management across stores, e-commerce, and marketplaces. Agentic workflows coordinate inventory allocation, fulfillment routing, and returns processing across SAP and Salesforce Commerce."},
                {"title": "deKorvai Product & Pricing Data Governance", "desc": "Continuous validation of product catalogs, pricing hierarchies, and promotional rules across POS, e-commerce, and ERP systems. Automated ETL pipelines ensure real-time data consistency."},
                {"title": "Personalization & Customer Intelligence", "desc": "Salesforce Data Cloud integration unifying in-store, online, and loyalty data for real-time personalization, targeted promotions, and predictive customer lifetime value modeling."},
                {"title": "Intelligent Supply Chain Management", "desc": "AI-powered demand forecasting integrated with SAP IBP and replenishment systems, enabling automated reorder triggers, allocation optimization, and vendor-managed inventory coordination."},
            ],
            "why_bcs": [
                "Orchestration platforms — not project-based consulting — embedding autonomous retail workflows permanently",
                "Symphony-driven near-zero touch order orchestration across omnichannel fulfillment networks",
                "Tri-modal intelligence enabling dynamic pricing, personalized promotions, and predictive inventory management",
                "Proven SAP Retail and Salesforce Commerce dual-stack integration expertise",
                "deKorvai ensuring product data consistency across millions of SKUs, channels, and pricing zones",
            ],
            "keywords": "retail digital transformation, omnichannel commerce, unified retail operations, sap retail solutions",
        },
        {
            "name": "Banking, Financial Services & Insurance (BFSI)",
            "desc_short": "Agentic orchestration for risk management, regulatory compliance, and customer experience across financial enterprises.",
            "description": "Financial institutions face intensifying regulatory scrutiny, cybersecurity threats, and customer demands for seamless digital experiences. BCS delivers agentic orchestration that connects core banking platforms, SAP FICO, Salesforce Financial Services Cloud, and compliance systems through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch regulatory reporting, automated risk assessment, and intelligent customer onboarding — moving financial enterprises beyond fragmented SI engagements toward continuous, platform-driven operational governance.",
            "features": [
                {"title": "Symphony Regulatory Reporting Orchestration", "desc": "Autonomous regulatory report generation connecting SAP FICO, risk engines, and reporting platforms. Agentic workflows handle data aggregation, validation, reconciliation, and submission with near-zero manual touchpoints."},
                {"title": "deKorvai Financial Data Quality & Scrambling", "desc": "Continuous validation of transaction records, customer data, and risk parameters against regulatory standards. Automated data scrambling ensures PII/PCI protection in non-production environments for compliant testing."},
                {"title": "Anugal Financial Access Governance", "desc": "Identity governance across core banking, SAP, and trading platforms with automated SoD conflict resolution, SOX/Basel compliance certification, and privileged access management for sensitive financial operations."},
                {"title": "Intelligent Customer Experience", "desc": "Salesforce Financial Services Cloud integration with AI-driven customer onboarding, KYC automation, and personalized financial advisory workflows powered by Data Cloud and Agentforce."},
            ],
            "why_bcs": [
                "Agentic System Integrator embedding autonomous compliance workflows — not one-time audit remediation projects",
                "Anugal identity governance purpose-built for SOX, Basel III, and PCI-DSS access control requirements",
                "Symphony-driven near-zero touch regulatory reporting reducing manual effort by up to 80%",
                "deKorvai financial data scrambling protecting PII/PCI data while maintaining test environment fidelity",
                "Proven dual-stack SAP FICO and Salesforce FSC expertise across banking and insurance enterprises",
            ],
            "keywords": "banking digital transformation, financial services technology, regulatory compliance automation, sap financial solutions",
        },
        {
            "name": "Public Sector",
            "desc_short": "Secure, compliant orchestration modernizing citizen services, procurement, and inter-agency operations for government enterprises.",
            "description": "Public sector organizations must modernize service delivery, improve operational transparency, and maintain rigorous compliance standards — all within constrained budgets and complex procurement frameworks. BCS delivers agentic orchestration that connects SAP for Public Sector, citizen engagement platforms, and grants management systems through Symphony-driven autonomous workflows. Our approach enables near-zero touch procurement processing, automated compliance monitoring, and intelligent citizen service delivery, transforming government operations beyond the limitations of traditional large-scale SI engagements.",
            "features": [
                {"title": "Symphony Procurement & Grants Orchestration", "desc": "Autonomous procurement lifecycle management connecting SAP MM/SRM, vendor portals, and compliance systems. Agentic workflows handle requisition routing, approval chains, and grant fund accounting with full audit traceability."},
                {"title": "deKorvai Constituent Data Quality", "desc": "Continuous validation and deduplication of citizen records, benefit eligibility data, and program enrollment information. Automated data scrambling protects PII in development and testing environments."},
                {"title": "Anugal Government Access Governance", "desc": "Identity governance across SAP, case management, and inter-agency systems with FedRAMP-aligned access controls, clearance-based provisioning, and automated compliance certification."},
                {"title": "Citizen Services Intelligence", "desc": "AI-driven case routing, service request prioritization, and predictive resource allocation enabling responsive citizen engagement across digital and in-person channels."},
            ],
            "why_bcs": [
                "Agentic orchestration reducing procurement cycle times by up to 50% through Symphony automation",
                "Anugal identity governance with clearance-based and role-based access controls for sensitive government systems",
                "deKorvai ensuring constituent data accuracy across inter-agency boundaries and legacy system migrations",
                "Tri-modal intelligence enabling predictive budget forecasting and proactive compliance monitoring",
                "Proven SAP for Public Sector expertise across federal, state, and local government agencies",
            ],
            "keywords": "government digital transformation, public sector modernization, citizen services technology, sap public sector solutions",
        },
        {
            "name": "High Tech",
            "desc_short": "Accelerated product lifecycle orchestration connecting R&D, manufacturing, and go-to-market for technology enterprises.",
            "description": "High-tech enterprises must compress product lifecycles, scale global operations, and maintain innovation velocity while managing complex partner ecosystems and subscription-based business models. BCS delivers agentic orchestration that connects SAP S/4HANA, Salesforce Revenue Cloud, and PLM platforms through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch order-to-revenue processing, automated partner management, and intelligent product lifecycle orchestration — delivering the orchestration density that traditional SIs cannot achieve with conventional project delivery.",
            "features": [
                {"title": "Symphony Order-to-Revenue Orchestration", "desc": "Autonomous order management connecting SAP SD, Salesforce CPQ, and billing platforms. Agentic workflows handle configuration, pricing, entitlement checks, and revenue recognition across subscription, perpetual, and consumption models."},
                {"title": "deKorvai Product & Partner Data Quality", "desc": "Continuous validation of product configurations, pricing rules, and partner hierarchies across SAP and Salesforce. Automated ETL pipelines ensure data consistency across global product catalogs and channel programs."},
                {"title": "Anugal IP & System Access Governance", "desc": "Identity governance across PLM, source code repositories, and enterprise systems with role-based access tailored to product teams, contractors, and partner organizations."},
                {"title": "Intelligent Partner Ecosystem Management", "desc": "Salesforce PRM and Data Cloud integration for automated partner onboarding, deal registration, MDF management, and co-selling analytics across global channel networks."},
            ],
            "why_bcs": [
                "Orchestration platforms, not project consulting — Symphony embeds autonomous workflows into high-tech operations permanently",
                "Near-zero touch order-to-revenue processing across complex subscription and consumption billing models",
                "deKorvai ensuring product configuration and pricing data integrity across global catalogs and partner programs",
                "Proven SAP and Salesforce integration expertise for high-tech quote-to-cash and PLM scenarios",
                "Anugal identity governance protecting IP assets with granular, role-based access across distributed development teams",
            ],
            "keywords": "high tech digital transformation, technology enterprise solutions, subscription revenue management, sap high tech solutions",
        },
        {
            "name": "Life Sciences",
            "desc_short": "Compliant, validated orchestration across clinical, commercial, and manufacturing operations for pharma, biotech, and medtech.",
            "description": "Life sciences companies operate under extraordinary regulatory scrutiny — from GxP-validated manufacturing systems to FDA 21 CFR Part 11 electronic records compliance. BCS delivers agentic orchestration that connects SAP for Life Sciences, Veeva, and quality management systems through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch batch record review, automated pharmacovigilance processing, and intelligent commercial operations — moving beyond the limitations of traditional validated-systems consultants toward continuous, platform-driven regulatory excellence.",
            "features": [
                {"title": "Symphony GxP-Validated Orchestration", "desc": "Autonomous workflow management across batch production, quality events, and deviation handling. Agentic processes coordinate SAP QM, LIMS, and MES within fully validated environments maintaining 21 CFR Part 11 compliance."},
                {"title": "deKorvai Clinical & Regulatory Data Quality", "desc": "Continuous validation of product masters, batch records, and serialization data against regulatory standards. Automated data scrambling creates GxP-compliant test datasets without exposing production patient or trial data."},
                {"title": "Anugal Regulated Systems Access Governance", "desc": "Identity governance across SAP, Veeva, LIMS, and clinical systems with validated access provisioning, electronic signature controls, and automated audit trail generation for FDA compliance."},
                {"title": "Commercial Intelligence & Launch Excellence", "desc": "Salesforce Health Cloud and Veeva CRM integration for HCP engagement tracking, formulary management, and AI-driven commercial analytics supporting product launch and lifecycle management."},
            ],
            "why_bcs": [
                "Agentic System Integrator with validated orchestration platforms — not just GxP consulting projects",
                "Symphony automation within FDA 21 CFR Part 11 validated environments, maintaining compliance while reducing manual effort",
                "Anugal identity governance with electronic signature controls and validated access provisioning for regulated systems",
                "deKorvai generating GxP-compliant scrambled test data preserving referential integrity across clinical datasets",
                "Deep SAP for Life Sciences and Veeva expertise across pharma, biotech, and medical device enterprises",
            ],
            "keywords": "life sciences digital transformation, pharma technology solutions, gxp validation, sap life sciences solutions",
        },
        {
            "name": "Professional Services",
            "desc_short": "Project-centric orchestration unifying resource management, delivery operations, and client engagement for services firms.",
            "description": "Professional services firms must optimize utilization, accelerate project delivery, and deepen client relationships — all while managing distributed workforces and complex billing structures. BCS delivers agentic orchestration that connects SAP S/4HANA Professional Services, Salesforce, and project management platforms through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch time-to-bill processing, automated resource optimization, and intelligent opportunity management — delivering orchestration density that differentiates BCS from traditional SIs who themselves operate as professional services firms.",
            "features": [
                {"title": "Symphony Project Delivery Orchestration", "desc": "Autonomous project lifecycle management connecting SAP PS/CATS, resource management, and billing systems. Agentic workflows handle staffing requests, timesheet validation, milestone billing, and revenue recognition with minimal manual touchpoints."},
                {"title": "deKorvai Resource & Financial Data Quality", "desc": "Continuous validation of employee skills profiles, project cost data, and billing rates across SAP and HR systems. Automated ETL pipelines ensure real-time alignment between engagement data and financial reporting."},
                {"title": "Intelligent Resource Optimization", "desc": "AI-driven resource matching integrating skills, availability, location, and client preferences for optimal staffing. Predictive utilization analytics enable proactive bench management and capacity planning."},
                {"title": "Client Engagement Intelligence", "desc": "Salesforce integration for pipeline management, client health scoring, and cross-sell analytics. Data Cloud unifies engagement history, satisfaction metrics, and delivery outcomes for 360-degree client intelligence."},
            ],
            "why_bcs": [
                "Orchestration platforms transforming services delivery — BCS practices what it preaches with Symphony-driven operations",
                "Near-zero touch time-to-bill processing reducing administrative overhead by up to 65%",
                "Tri-modal intelligence enabling predictive resource optimization and proactive utilization management",
                "deKorvai ensuring skills, rate, and financial data integrity across complex multi-entity services organizations",
                "Proven SAP Professional Services and Salesforce CRM integration for mid-market and enterprise services firms",
            ],
            "keywords": "professional services technology, psa implementation, resource management solutions, sap professional services",
        },
        {
            "name": "Engineering & Construction",
            "desc_short": "Project-centric orchestration connecting design, procurement, field operations, and financial controls for capital-intensive enterprises.",
            "description": "Engineering and construction enterprises manage large-scale, capital-intensive projects with complex procurement chains, dispersed field workforces, and stringent safety and compliance requirements. BCS delivers agentic orchestration that connects SAP S/4HANA for Engineering & Construction, project management systems, and field operations platforms through Symphony-driven autonomous workflows. Our tri-modal intelligence approach enables near-zero touch procurement processing, automated project cost controls, and intelligent field workforce management — replacing fragmented SI engagements with continuous orchestration that scales across multi-billion dollar project portfolios.",
            "features": [
                {"title": "Symphony Project Controls Orchestration", "desc": "Autonomous project cost management connecting SAP PS, procurement, and subcontractor systems. Agentic workflows handle change orders, progress billing, cost forecasting, and earned value analysis with real-time visibility."},
                {"title": "deKorvai Engineering Data Quality", "desc": "Continuous validation of material specifications, vendor qualifications, and project cost data across SAP, BIM systems, and procurement platforms. Automated ETL ensures data integrity across project lifecycle phases."},
                {"title": "Anugal Project Access Governance", "desc": "Identity governance across SAP, project management, and field systems with role-based access tailored to project phases, contractor tiers, and safety certification requirements."},
                {"title": "Intelligent Field Operations", "desc": "AI-driven workforce scheduling, safety compliance monitoring, and equipment utilization tracking integrated with SAP PM and mobile field platforms for proactive site management."},
            ],
            "why_bcs": [
                "Agentic orchestration platform managing project controls autonomously — not traditional project management consulting",
                "Symphony-driven near-zero touch procurement and change order processing across complex contractor hierarchies",
                "deKorvai ensuring material, cost, and vendor data integrity across multi-billion dollar project portfolios",
                "Anugal identity governance with contractor-aware, phase-based access provisioning for project security",
                "Proven SAP Engineering & Construction expertise combined with field operations integration capabilities",
            ],
            "keywords": "engineering construction technology, capital project management, construction digital transformation, sap engineering solutions",
        },
    ]


    # =====================================================
    # GENERATE PAGES
    # =====================================================

    print("\n=== Generating Industry Pages ===\n")

    # --- INDUSTRIES LANDING PAGE ---
    industry_children = []
    for ind in INDUSTRIES:
        slug = slugify(ind["name"])
        industry_children.append({
            "title": ind["name"],
            "href": f"{slug}.html",
            "desc": ind["desc_short"],
        })

    content = l1_landing(
        "Industries We Serve",
        "INDUSTRIES",
        "Agentic orchestration purpose-built for your industry. BCS delivers platform-driven transformation across manufacturing, financial services, healthcare, and beyond.",
        "Traditional system integrators apply the same generic playbook to every industry. BCS takes a fundamentally different approach: our Symphony, Anugal, and deKorvai platforms embed industry-specific autonomous workflows, governance policies, and data quality rules directly into your enterprise operations. The result is orchestration density and near-zero touch operations that project-based consulting simply cannot achieve.",
        industry_children,
        related_platforms=["Symphony", "Anugal", "deKorvai"],
        depth=1,
    )

    html = page_template(
        "Industries We Serve",
        "Industry-specific agentic orchestration and enterprise transformation by BCS — the Agentic System Integrator",
        "industry solutions, enterprise transformation, agentic orchestration, manufacturing technology, financial services technology, healthcare technology",
        [("Industries", None)],
        content,
        depth=1,
        canonical_path="industries/index.html",
        cta_title="Ready to Transform Your Enterprise?",
        cta_desc="See how BCS platforms and services can deliver measurable outcomes for your organization.",
    )
    write_page(f"{ROOT}/industries/index.html", html)


    # --- INDIVIDUAL INDUSTRY DETAIL PAGES ---
    for ind in INDUSTRIES:
        slug = slugify(ind["name"])
        content = detail_page(
            ind["name"],
            "INDUSTRIES",
            ind["description"],
            ind["features"],
            why_bcs=ind["why_bcs"],
            depth=1,
        )
        html = page_template(
            ind["name"],
            ind["description"][:160],
            ind["keywords"],
            [("Industries", "index.html"), (ind["name"], None)],
            content,
            depth=1,
            canonical_path=f"industries/{slug}.html",
            cta_title="Ready to Transform Your Enterprise?",
            cta_desc="See how BCS platforms and services can deliver measurable outcomes for your organization.",
        )
        write_page(f"{ROOT}/industries/{slug}.html", html)


    print("\n=== Industry Pages Generation Complete ===\n")



if __name__ == "__main__":
    generate()
