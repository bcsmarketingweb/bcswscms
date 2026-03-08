#!/usr/bin/env python3
"""Generate all sub-pages for BCS website from sitemap data."""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from templates import slugify, page_template, l1_landing, detail_page, insights_listing, write_page, truncate_description


def generate():
    """Generate all solutions and insights pages."""

    # =====================================================
    # SOLUTIONS DATA
    # =====================================================

    print("\n=== Generating Solutions Pages ===\n")

    # --- 1. ENTERPRISE TRANSFORMATION ---
    et_children = [
        {"title": "SAP Business Suite", "href": "sap-business-suite.html",
         "desc": "Complete SAP portfolio — RISE, GROW, Cloud ERP, and BTP — orchestrated by Symphony for near-zero touch post-go-live operations."},
        {"title": "SAP Analytics Cloud", "href": "sap-analytics-cloud.html",
         "desc": "Unified analytics and planning with deKorvai-validated data and Symphony-orchestrated refresh cycles for always-accurate insights."},
        {"title": "SAP Joule (AI Copilot)", "href": "sap-joule.html",
         "desc": "AI copilot aligned with BCS's tri-modal intelligence model — evolving from conversational agentic to ambient autonomous operations."},
        {"title": "SAP SuccessFactors (HXM)", "href": "sap-successfactors.html",
         "desc": "Human Experience Management with Anugal-governed identity lifecycle and Symphony-orchestrated HR workflows."},
        {"title": "SAP GRC", "href": "sap-grc.html",
         "desc": "Enterprise compliance supercharged by Anugal IGA — governing access across SAP and the 70% of applications traditional tools miss."},
        {"title": "SAP Toolchain", "href": "sap-toolchain.html",
         "desc": "Signavio, LeanIX, WalkMe, and Cloud ALM — orchestrated by Symphony for autonomous transformation lifecycle management."},
    ]

    content = l1_landing(
        "Enterprise Transformation",
        "Solutions",
        "Modernize your digital core with BCS — the Agentic System Integrator. Symphony-orchestrated migrations, deKorvai-validated data, and Anugal-governed access deliver near-zero touch operations post-go-live.",
        "BCS delivers end-to-end transformation powered by SAP's intelligent suite — but unlike traditional SIs, we embed Symphony orchestration into every migration, ensuring continuous autonomous operations post-go-live. Our deKorvai platform validates data quality throughout, while Anugal governs access from day one. The result: tri-modal intelligence that evolves your enterprise from rule-based automation to ambient, self-healing operations with unmatched orchestration density.",
        et_children,
        related_platforms=["Symphony", "deKorvai", "Anugal"]
    )
    html = page_template("Enterprise Transformation", "Enterprise transformation consulting and cloud ERP modernization by BCS", "enterprise transformation consulting, cloud erp modernization, intelligent enterprise enablement", [("Solutions", "../../index.html#solutions"), ("Enterprise Transformation", None)], content, canonical_path="solutions/enterprise-transformation/index.html")
    write_page(f"{ROOT}/solutions/enterprise-transformation/index.html", html)

    # SAP Business Suite sub-page
    bs_children = [
        {"title": "SAP Cloud ERP", "href": "sap-cloud-erp.html",
         "desc": "Core ERP connecting finance, supply chain, and analytics. BCS delivers clean-core modernization and process agility."},
        {"title": "RISE with SAP", "href": "rise-with-sap.html",
         "desc": "End-to-end transformation-as-a-service. Migration, modernization, and continuous innovation with managed support."},
        {"title": "GROW with SAP", "href": "grow-with-sap.html",
         "desc": "Rapid ERP adoption for mid-market enterprises through standardized cloud templates and prebuilt integrations."},
        {"title": "SAP BTP", "href": "sap-business-technology-platform-btp.html",
         "desc": "SAP's digital backbone connecting data, AI, and automation. BCS enables low-code extensions and integration on BTP."},
    ]
    content = l1_landing("SAP Business Suite", "Enterprise Transformation", "The complete portfolio of SAP enterprise solutions — orchestrated by BCS's Symphony platform. RISE, GROW, Cloud ERP, and BTP unified into a cohesive, autonomously-managed modernization framework.", "SAP's enterprise suite powers the world's most critical business processes. As the Agentic System Integrator, BCS goes beyond implementation — we embed Symphony orchestration into every component, from Cloud ERP deployment to BTP extension development, enabling near-zero touch operations. deKorvai ensures data integrity across migrations, and Anugal governs access from day one, delivering measurable value through orchestration density, not consultant headcount.", bs_children)
    html = page_template("SAP Business Suite", "SAP Business Suite overview and implementation by BCS", "sap business suite overview, intelligent enterprise suite, sap digital transformation", [("Solutions", "../../index.html#solutions"), ("Enterprise Transformation", "index.html"), ("SAP Business Suite", None)], content, canonical_path="solutions/enterprise-transformation/sap-business-suite.html")
    write_page(f"{ROOT}/solutions/enterprise-transformation/sap-business-suite.html", html)

    # L3 pages under SAP Business Suite
    for item in [
        ("SAP Cloud ERP", "Core ERP connecting finance, supply chain, and analytics — with Symphony-orchestrated batch operations and deKorvai-validated data ensuring near-zero touch post-go-live operations.",
         [{"title": "Intelligent Finance", "desc": "Symphony-orchestrated financial close, real-time reporting, and predictive analytics across all company codes with autonomous period-end processing."},
          {"title": "Supply Chain Excellence", "desc": "End-to-end visibility from procurement to delivery with embedded AI-driven demand sensing and Symphony-managed batch operations."},
          {"title": "Clean Core Architecture", "desc": "Extension-first approach keeping your core clean while Symphony orchestrates custom innovation on BTP — no manual intervention required."},
          {"title": "deKorvai-Powered Data Integrity", "desc": "Continuous data quality monitoring, validation, and remediation across all ERP modules through deKorvai's unified engine."}],
         ["Deep SAP S/4HANA expertise across 60+ enterprise deployments — as an Agentic System Integrator, not just a consulting firm", "Symphony-powered automated testing, validation, and post-migration autonomous operations", "deKorvai data quality assurance throughout migration lifecycle — quality, scrambling, and ETL in one platform", "Anugal-governed access control from day one, closing the identity governance gap traditional SIs ignore"],
         "sap cloud erp, s4hana cloud, intelligent enterprise core, agentic system integrator"),
        ("RISE with SAP", "End-to-end transformation-as-a-service — amplified by BCS's Agentic System Integrator approach. Symphony orchestration, deKorvai validation, and Anugal governance embedded from assessment through hypercare.",
         [{"title": "Business Transformation", "desc": "Process redesign aligned with SAP best practices — with Symphony orchestrating the transition from rule-based to ambient autonomous operations."},
          {"title": "Symphony-Orchestrated Migration", "desc": "Seamless cloud migration with Symphony managing batch operations, cutover sequences, and validation — reducing manual effort by up to 85%."},
          {"title": "Continuous Innovation", "desc": "Post-go-live innovation sprints leveraging BTP, AI, and Symphony's orchestration control plane for autonomous operations."},
          {"title": "Near-Zero Touch Managed Operations", "desc": "BCS-managed support powered by Symphony — autonomous monitoring, self-healing workflows, and tri-modal intelligence escalation."}],
         ["SAP Gold Partner with PE-Sell, Build, and ALM certifications — the only ASI delivering RISE with embedded orchestration platforms", "Symphony orchestration for automated landscape management achieving near-zero touch operations", "deKorvai ensures data readiness before, during, and after migration — quality, scrambling, and ETL unified", "Proven track record with Heineken, P&G, and other global enterprises — outcomes powered by orchestration density, not consultant headcount"],
         "rise with sap, cloud erp transformation, sap private edition migration, agentic system integrator"),
        ("GROW with SAP", "Rapid ERP adoption for mid-market enterprises — with BCS's ASI approach embedding Symphony orchestration and deKorvai data quality from day one, not as afterthoughts.",
         [{"title": "Rapid Deployment", "desc": "Pre-configured industry templates with Symphony-orchestrated provisioning enabling go-live in weeks, not months."},
          {"title": "Standardized Processes", "desc": "SAP best-practice processes out of the box with deKorvai-validated data quality ensuring clean operations from the start."},
          {"title": "Scalable Foundation", "desc": "Start lean and scale functionality as your business grows — Symphony's orchestration density scales operations without adding headcount."},
          {"title": "Anugal-Governed Access", "desc": "Born-in-cloud ERP with Anugal identity governance from day one — automated access reviews, SoD compliance, and audit readiness."}],
         ["Accelerated deployment methodology embedding ASI orchestration for mid-market — not just implementation, but autonomous operations", "Symphony-powered integration templates and batch automation for common enterprise scenarios", "deKorvai data validation ensuring clean data from first transaction — quality, scrambling, and ETL unified", "Orchestration density means lower total cost of ownership — BCS scales platforms, not consultants"],
         "grow with sap, midmarket cloud erp, sap rapid deployment, agentic system integrator"),
        ("SAP Business Technology Platform (BTP)", "SAP's digital backbone — amplified by BCS's Symphony orchestration control plane. Connect data, AI, and automation across applications with near-zero touch operations.",
         [{"title": "Application Development", "desc": "Low-code and pro-code development with SAP Build — orchestrated by Symphony for automated deployment, testing, and lifecycle management."},
          {"title": "Symphony-Integrated Connectivity", "desc": "API-led connectivity between SAP, Salesforce, and third-party systems — with Symphony orchestrating batch operations and monitoring across all integrations."},
          {"title": "deKorvai Data & Analytics", "desc": "SAP Datasphere and Analytics Cloud powered by deKorvai's data quality engine — ensuring unified, validated data models and real-time insights."},
          {"title": "Agentic AI & Automation", "desc": "Embedded AI services and tri-modal intelligence — evolving from rule-based automation through conversational agentic to ambient autonomous operations."}],
         ["Certified BTP Build Partner — the only ASI with Symphony integration for orchestrated BTP operations", "Tri-modal intelligence approach: evolve from rule-based to conversational agentic to ambient autonomous operations on BTP", "Symphony + BTP integration enables near-zero touch enterprise operations with unmatched orchestration density", "deKorvai and Anugal extend BTP with enterprise-grade data quality and identity governance"],
         "sap btp implementation, enterprise integration and automation, low-code app development, agentic system integrator"),
    ]:
        slug = slugify(item[0])
        features = item[2]
        why_bcs = item[3]
        kw = item[4]
        content = detail_page(item[0], "Enterprise Transformation", item[1], features, why_bcs=why_bcs)
        html = page_template(item[0], truncate_description(item[1]), kw, [("Solutions", "../../index.html#solutions"), ("Enterprise Transformation", "index.html"), (item[0], None)], content, canonical_path=f"solutions/enterprise-transformation/{slug}.html")
        write_page(f"{ROOT}/solutions/enterprise-transformation/{slug}.html", html)

    # L2 pages under Enterprise Transformation
    for item in [
        ("SAP Analytics Cloud", "SAP Analytics Cloud (SAC)", "Unified analytics and planning platform — powered by deKorvai-validated data and Symphony-orchestrated refresh cycles for always-accurate, always-current enterprise insights.",
         [{"title": "Business Intelligence", "desc": "Interactive dashboards across all SAP and non-SAP data sources — with deKorvai ensuring data quality and consistency across every visualization."},
          {"title": "Predictive Planning", "desc": "ML-powered forecasting for financial planning and demand sensing — with Symphony orchestrating automated model refreshes and data pipeline operations."},
          {"title": "Enterprise Planning", "desc": "Integrated planning across finance, supply chain, and operations — with Symphony-managed batch operations ensuring real-time scenario accuracy."},
          {"title": "Augmented Analytics", "desc": "AI-driven insights and natural language queries — part of BCS's tri-modal intelligence journey from rule-based to ambient autonomous analytics."}],
         "sap analytics cloud, enterprise data planning, predictive analytics, agentic system integrator"),
        ("SAP Joule", "SAP Joule (AI Copilot)", "AI-powered assistant aligned with BCS's tri-modal intelligence model — evolving from copilot (conversational agentic) toward ambient autonomous operations across SAP.",
         [{"title": "Natural Language Interaction", "desc": "Ask questions, trigger workflows, and get insights in plain English — the conversational agentic layer of BCS's tri-modal intelligence approach."},
          {"title": "Context-Aware Actions", "desc": "Joule understands your role and business context — Symphony enriches this with orchestration awareness across your entire enterprise landscape."},
          {"title": "Cross-Application Intelligence", "desc": "Works across S/4HANA, SuccessFactors, Ariba, and BTP — with Symphony coordinating cross-application workflows that Joule initiates."},
          {"title": "Ambient Operations Path", "desc": "BCS maps Joule capabilities to the tri-modal maturity model — rule-based today, conversational agentic now, ambient autonomous tomorrow."}],
         "sap joule ai copilot, intelligent automation, conversational ai for erp, tri-modal intelligence"),
        ("SAP SuccessFactors", "SAP SuccessFactors (HXM)", "End-to-end Human Experience Management with Anugal-governed identity lifecycle, Symphony-orchestrated HR workflows, and deKorvai-validated employee data.",
         [{"title": "Core HR & Payroll", "desc": "Global HR management with Symphony-orchestrated payroll batch processing, time tracking, and Anugal-governed compliance automation."},
          {"title": "Talent Management", "desc": "Recruiting, onboarding, learning, and succession planning — with Anugal automating access provisioning and de-provisioning across the employee lifecycle."},
          {"title": "Employee Experience", "desc": "Continuous listening and engagement surveys — with Symphony orchestrating automated action workflows based on survey triggers."},
          {"title": "Workforce Analytics", "desc": "People analytics and headcount planning powered by deKorvai-validated data — ensuring diversity metrics and AI recommendations are based on clean, governed data."}],
         "sap successfactors implementation, hxm solutions, workforce transformation, agentic system integrator"),
        ("SAP GRC", "SAP Governance, Risk & Compliance", "Enterprise compliance and access governance — supercharged by Anugal IGA for the 70% of applications traditional GRC tools can't reach, with Symphony-orchestrated continuous monitoring.",
         [{"title": "Access Control + Anugal", "desc": "Automated SoD conflict detection across SAP — extended by Anugal to govern access across Salesforce, ServiceNow, Dynamics, and custom applications."},
          {"title": "Symphony-Orchestrated Control Monitoring", "desc": "Continuous control monitoring with Symphony-automated testing cycles, real-time dashboards, and autonomous remediation workflows."},
          {"title": "Risk Management", "desc": "Enterprise risk identification and mitigation with Symphony-orchestrated workflow governance and Anugal identity risk correlation."},
          {"title": "Autonomous Audit", "desc": "End-to-end audit lifecycle with Symphony-managed evidence collection, Anugal access attestation, and deKorvai-validated data integrity."}],
         "sap governance risk and compliance, grc implementation, enterprise audit automation, anugal iga"),
        ("SAP Toolchain", "SAP Transformation Toolchain", "SAP's enablement ecosystem — Signavio, LeanIX, WalkMe, and Cloud ALM — orchestrated by Symphony for autonomous transformation lifecycle management from design to run.",
         [{"title": "SAP Signavio", "desc": "Process transformation suite for mapping and optimizing workflows — with Symphony automating the continuous process improvement cycle."},
          {"title": "SAP LeanIX", "desc": "Enterprise architecture governance — integrated with Symphony's orchestration control plane for real-time landscape visibility and impact analysis."},
          {"title": "SAP WalkMe", "desc": "Digital adoption platform — with Symphony-tracked adoption metrics feeding BCS's tri-modal intelligence maturity model."},
          {"title": "SAP Cloud ALM", "desc": "End-to-end lifecycle management — with Symphony extending Cloud ALM's monitoring into autonomous, self-healing operational workflows."}],
         "sap toolchain, sap implementation tools, sap transformation lifecycle, process optimization, agentic system integrator"),
    ]:
        slug = slugify(item[0])
        content = detail_page(item[1], "Enterprise Transformation", item[2], item[3])
        html = page_template(item[1], truncate_description(item[2]), item[4], [("Solutions", "../../index.html#solutions"), ("Enterprise Transformation", "index.html"), (item[1], None)], content, canonical_path=f"solutions/enterprise-transformation/{slug}.html")
        write_page(f"{ROOT}/solutions/enterprise-transformation/{slug}.html", html)


    # --- 2. CUSTOMER EXPERIENCE TRANSFORMATION ---
    cx_children = [
        {"title": "Salesforce Sales Cloud", "href": "salesforce-sales-cloud.html", "desc": "Symphony-orchestrated pipeline automation, forecasting, and analytics for accelerated revenue velocity with near-zero touch operations."},
        {"title": "Salesforce Service Cloud", "href": "salesforce-service-cloud.html", "desc": "Omnichannel service transformation with agentic AI routing, Symphony-managed SLA governance, and tri-modal intelligence escalation."},
        {"title": "Salesforce Marketing Cloud", "href": "salesforce-marketing-cloud.html", "desc": "Data-driven engagement powered by deKorvai-validated audience data and Symphony-orchestrated campaign operations."},
        {"title": "Salesforce Experience Cloud", "href": "salesforce-experience-cloud.html", "desc": "Partner and customer portals with Anugal-governed access, analytics, and community collaboration."},
        {"title": "Salesforce Data Cloud", "href": "salesforce-data-cloud.html", "desc": "Unified customer data orchestration powered by deKorvai's data quality, scrambling, and ETL capabilities."},
        {"title": "Agentforce", "href": "agentforce.html", "desc": "Agentic AI augmentation — the conversational layer of BCS's tri-modal intelligence model for autonomous CX operations."},
        {"title": "Salesforce Revenue Cloud", "href": "salesforce-revenue-cloud.html", "desc": "Symphony-orchestrated pricing, approvals, and quote governance with autonomous CPQ-Finance workflows."},
        {"title": "Field Service Lightning", "href": "field-service-lightning.html", "desc": "Symphony-coordinated scheduling, dispatch optimization, and mobile-first field operations with near-zero touch dispatching."},
        {"title": "MuleSoft Anypoint", "href": "mulesoft-anypoint-platform.html", "desc": "API-led integration connecting Salesforce with SAP and enterprise systems — orchestrated by Symphony's control plane."},
        {"title": "Salesforce AppExchange", "href": "salesforce-appexchange.html", "desc": "Enterprise app development extending Salesforce with Anugal-governed access and Symphony-managed lifecycle operations."},
    ]

    content = l1_landing("Customer Experience Transformation", "Solutions", "Accelerate revenue and delight customers with BCS — the Agentic System Integrator. Symphony-orchestrated cross-cloud workflows, deKorvai-validated CRM data, and tri-modal intelligence evolve your CX from rule-based to ambient.", "BCS transforms customer experience through Salesforce implementations powered by agentic orchestration. Symphony coordinates cross-cloud workflows, deKorvai ensures CRM data integrity, and our tri-modal intelligence approach evolves your CX from rule-based automation to ambient, self-healing operations. Unlike traditional SIs who deliver projects and walk away, BCS embeds orchestration density into every engagement — scaling outcomes, not consultants.", cx_children, related_platforms=["Symphony", "deKorvai", "MuleSoft"])
    html = page_template("Customer Experience Transformation", "Customer experience and CRM transformation with Salesforce by BCS", "customer experience management, CRM software, salesforce CRM", [("Solutions", "../../index.html#solutions"), ("Customer Experience", None)], content, canonical_path="solutions/customer-experience/index.html")
    write_page(f"{ROOT}/solutions/customer-experience/index.html", html)

    # CX detail pages
    cx_details = [
        ("Salesforce Sales Cloud", "Symphony-orchestrated pipeline automation, forecasting, and CRM adoption. BCS's ASI approach accelerates revenue velocity through agentic orchestration and near-zero touch sales operations.",
         [{"title": "Symphony-Orchestrated Pipeline", "desc": "Visual pipeline with AI-powered scoring — Symphony automates lead assignment, activity tracking, and conversion analytics across cross-cloud workflows."},
          {"title": "Forecasting & Analytics", "desc": "Predictive forecasting with deKorvai-validated pipeline data ensuring revenue intelligence is based on clean, governed information."},
          {"title": "Agentic Sales Automation", "desc": "Symphony-managed workflow automation for lead assignment, follow-ups, and approvals — evolving from rule-based to ambient autonomous operations."},
          {"title": "Mobile CRM", "desc": "Full-featured mobile experience with Symphony-orchestrated offline sync, ensuring field sales operate with near-zero touch data consistency."}],
         "sales pipeline automation, crm sales execution, agentic system integrator"),
        ("Salesforce Service Cloud", "Omnichannel service transformation powered by BCS's tri-modal intelligence model. Symphony-orchestrated case routing, agentic SLA governance, and self-healing service operations.",
         [{"title": "Symphony-Orchestrated Routing", "desc": "Intelligent case distribution across all channels — Symphony coordinates cross-system workflows and escalation paths autonomously."},
          {"title": "Tri-Modal AI Service", "desc": "Einstein AI enhanced by BCS's tri-modal intelligence — from rule-based routing to conversational agentic triage to ambient self-healing operations."},
          {"title": "Knowledge Management", "desc": "Centralized knowledge base with AI search — deKorvai ensures knowledge article data quality and Symphony orchestrates content lifecycle automation."},
          {"title": "Self-Service Portals", "desc": "Anugal-governed customer portals reducing case volume through guided self-resolution with secure identity management."}],
         "customer service automation, omnichannel case management, agentic system integrator"),
        ("Salesforce Marketing Cloud", "Data-driven engagement powered by deKorvai-validated audience data and Symphony-orchestrated campaign operations. BCS's ASI approach delivers measurable campaign performance through orchestration density.",
         [{"title": "Journey Builder", "desc": "Symphony-orchestrated customer journeys across email, SMS, social, and advertising — automated campaign operations with near-zero touch execution."},
          {"title": "deKorvai Audience Segmentation", "desc": "AI-driven segmentation powered by deKorvai-validated data — ensuring behavioral, demographic, and predictive targeting is based on clean, governed profiles."},
          {"title": "Campaign Analytics", "desc": "Real-time dashboards with deKorvai-validated attribution data — Symphony orchestrates automated reporting and performance optimization cycles."},
          {"title": "Personalization Engine", "desc": "Dynamic content personalization powered by deKorvai-unified customer data and Symphony-orchestrated cross-channel delivery."}],
         "enterprise marketing automation, digital engagement strategy, agentic system integrator"),
        ("Salesforce Experience Cloud", "Partner and customer portals with Anugal-governed access, Symphony-orchestrated workflows, and deKorvai-validated data — enterprise collaboration powered by the ASI approach.",
         [{"title": "Customer Portals", "desc": "Branded self-service portals with Anugal-governed access control and Symphony-orchestrated case management workflows."},
          {"title": "Partner Communities", "desc": "Channel partner portals with Anugal identity governance for secure deal registration, co-marketing, and performance analytics."},
          {"title": "Employee Experience", "desc": "Internal portals with Anugal-governed access to HR services, IT support, and Symphony-orchestrated cross-departmental workflows."},
          {"title": "CMS & Content", "desc": "Headless CMS with deKorvai-validated content metadata and Symphony-managed multilingual publishing workflows."}],
         "digital experience portal, enterprise collaboration solutions, agentic system integrator"),
        ("Salesforce Data Cloud", "Unified customer data orchestration powered by deKorvai's three capabilities — data quality, data scrambling, and ETL — delivering a truly governed Customer 360.",
         [{"title": "deKorvai Data Unification", "desc": "Connect and harmonize customer data from any source — deKorvai's ETL engine ensures quality, consistency, and governance across every profile."},
          {"title": "Identity Resolution + Anugal", "desc": "AI-powered identity matching enhanced by Anugal's identity governance — resolving identities across devices, channels, and enterprise systems."},
          {"title": "Predictive Models", "desc": "ML models for churn prediction and propensity scoring built on deKorvai-validated data — ensuring predictions are only as good as the data quality behind them."},
          {"title": "Symphony-Orchestrated Activation", "desc": "Trigger personalized experiences across Marketing, Sales, and Service — Symphony orchestrates cross-cloud activation workflows autonomously."}],
         "customer 360 platform, data unification consulting, dekorvai data quality"),
        ("Agentforce", "The conversational agentic layer of BCS's tri-modal intelligence model. AI augmentation coordinated by Symphony for cross-platform autonomous operations, not just single-cloud chatbots.",
         [{"title": "Agentic AI Agents", "desc": "Autonomous agents handling inquiries and case triage — part of BCS's tri-modal evolution from rule-based to conversational to ambient operations."},
          {"title": "Symphony-Coordinated Copilot", "desc": "AI-assisted selling with Symphony orchestrating cross-system context — pulling data from SAP, OpenText, and Salesforce for truly intelligent recommendations."},
          {"title": "Cross-Platform Workflow Automation", "desc": "Symphony enables Agentforce to trigger multi-step processes across Salesforce, SAP, and any enterprise system — not just within a single cloud."},
          {"title": "Custom Agent Builder", "desc": "Build AI agents with Symphony-orchestrated backends — agents that operate autonomously across your entire enterprise, governed by Anugal."}],
         "ai for customer service, intelligent agent automation, tri-modal intelligence, agentic system integrator"),
        ("Salesforce Revenue Cloud", "Symphony-orchestrated pricing, approvals, and quote governance. Revenue acceleration through autonomous CPQ-Finance workflows powered by BCS's ASI approach.",
         [{"title": "CPQ (Configure-Price-Quote)", "desc": "Guided selling with Symphony-orchestrated approval workflows — complex configuration, dynamic pricing, and autonomous approval routing."},
          {"title": "Billing & Invoicing", "desc": "Symphony-managed automated billing for subscription, usage-based, and one-time models with near-zero touch invoice generation."},
          {"title": "Revenue Intelligence", "desc": "AI-powered pipeline inspection built on deKorvai-validated data — ensuring deal health scoring and forecast accuracy reflect true data quality."},
          {"title": "Contract Lifecycle", "desc": "End-to-end contract management with Anugal-governed access controls and Symphony-orchestrated renewal workflows."}],
         "configure price quote implementation, enterprise cpq solutions, agentic system integrator"),
        ("Field Service Lightning", "Symphony-coordinated intelligent field operations with autonomous scheduling, dispatch optimization, and near-zero touch mobile workforce management.",
         [{"title": "Symphony Smart Scheduling", "desc": "AI-optimized scheduling orchestrated by Symphony — considering skills, location, parts, and SLAs with autonomous dispatch decisions."},
          {"title": "Autonomous Dispatch", "desc": "Symphony-managed real-time dispatch with autonomous routing, escalation, and re-optimization — near-zero touch operations."},
          {"title": "Mobile Workforce", "desc": "Offline-capable mobile app with Symphony-orchestrated data sync and deKorvai-validated work order data across all field operations."},
          {"title": "Asset Management", "desc": "IoT-connected asset tracking with Symphony-orchestrated predictive maintenance workflows and autonomous service ticket generation."}],
         "field service management, mobile workforce automation, technician scheduling optimization, agentic system integrator"),
        ("MuleSoft Anypoint Platform", "API-led integration architecture connecting Salesforce with SAP and enterprise systems — orchestrated by Symphony's control plane for autonomous, self-healing integration operations.",
         [{"title": "Symphony-Orchestrated API Connectivity", "desc": "Three-layer API architecture with Symphony managing batch operations, monitoring, and autonomous error recovery across all integrations."},
          {"title": "Pre-Built Connectors", "desc": "350+ connectors for SAP, Salesforce, and cloud services — with Symphony orchestrating connector lifecycle, health monitoring, and auto-scaling."},
          {"title": "API Management + Anugal", "desc": "Full lifecycle API governance with Anugal-managed identity and access policies, security enforcement, and Symphony-orchestrated analytics."},
          {"title": "Event-Driven Integration", "desc": "Real-time event streaming with Symphony coordinating cross-system change data capture for responsive, near-zero touch enterprise operations."}],
         "api integration strategy, hybrid integration platform, agentic system integrator"),
        ("Salesforce AppExchange", "Enterprise app development extending Salesforce — with Anugal-governed access, deKorvai-validated data quality, and Symphony-managed lifecycle operations.",
         [{"title": "Custom App Development", "desc": "Lightning-native applications built with Symphony-orchestrated CI/CD pipelines and deKorvai-validated test data."},
          {"title": "ISV Partnerships", "desc": "Strategic app partnerships with Symphony-managed integration operations — ensuring all extensions operate within the orchestration control plane."},
          {"title": "Anugal App Governance", "desc": "Anugal-governed security review, access control validation, and ongoing identity lifecycle management for all installed applications."},
          {"title": "Integration Testing", "desc": "Symphony-orchestrated testing frameworks with deKorvai-validated test data ensuring app compatibility across Salesforce editions."}],
         "salesforce appexchange development, crm app customization, agentic system integrator"),
    ]

    for item in cx_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Customer Experience", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Solutions", "../../index.html#solutions"), ("Customer Experience", "index.html"), (item[0], None)], content, canonical_path=f"solutions/customer-experience/{slug}.html")
        write_page(f"{ROOT}/solutions/customer-experience/{slug}.html", html)


    # --- 3. ENTERPRISE CONTENT TRANSFORMATION ---
    oc_children = [
        {"title": "OpenText Extended ECM", "href": "opentext-extended-ecm.html", "desc": "Symphony-orchestrated content management across SAP, Salesforce, and Microsoft with Anugal-governed access policies."},
        {"title": "OpenText Core Archive", "href": "opentext-core-archive.html", "desc": "Cloud-native archiving with deKorvai-validated data quality, Symphony-managed retention cycles, and Anugal audit-ready access governance."},
        {"title": "OpenText Info Archive", "href": "opentext-info-archive.html", "desc": "Compliant data archiving and application decommissioning with deKorvai data validation and Symphony-orchestrated retention workflows."},
        {"title": "OpenText Capture", "href": "opentext-capture.html", "desc": "AI-driven OCR and data extraction with deKorvai quality validation and Symphony-orchestrated classification workflows."},
        {"title": "OpenText Process Automation", "href": "opentext-process-automation.html", "desc": "Low-code workflow orchestration amplified by Symphony's control plane for autonomous, cross-system content operations."},
        {"title": "OpenText DAM", "href": "opentext-digital-asset-management.html", "desc": "Centralized brand asset management with Symphony-orchestrated multichannel publishing and Anugal-governed access."},
        {"title": "OpenText RightFax", "href": "opentext-rightfax.html", "desc": "Symphony-automated secure document exchange and fax operations for regulated industries with Anugal compliance governance."},
        {"title": "OpenText Content Hub", "href": "opentext-content-hub.html", "desc": "Cloud content platform with deKorvai-driven metadata quality and Symphony-orchestrated lifecycle automation."},
        {"title": "OpenText Exstream", "href": "opentext-exstream.html", "desc": "Symphony-orchestrated omnichannel communications with deKorvai-validated templates and near-zero touch batch generation."},
        {"title": "OpenText Documentum", "href": "opentext-documentum.html", "desc": "Regulated content management with Symphony-orchestrated workflows, Anugal access governance, and autonomous compliance monitoring."},
    ]

    content = l1_landing("Enterprise Content Transformation", "Solutions", "Modernize enterprise content with BCS — the Agentic System Integrator. Symphony-orchestrated content workflows, deKorvai-driven data quality for archives, and Anugal-governed access policies transform static repositories into autonomous information systems.", "BCS modernizes enterprise content management with OpenText — amplified by Symphony's orchestration engine. Automated content workflows, deKorvai-driven data quality for archives, and Anugal-governed access policies transform static content repositories into intelligent, autonomous information systems. Our Agentic System Integrator approach delivers orchestration density that scales content operations without scaling headcount.", oc_children, related_platforms=["Symphony", "deKorvai", "Anugal"])
    html = page_template("Enterprise Content Transformation", "OpenText enterprise content management and ECM modernization by BCS", "opentext solutions, enterprise content management, ecm modernization", [("Solutions", "../../index.html#solutions"), ("Enterprise Content", None)], content, canonical_path="solutions/enterprise-content/index.html")
    write_page(f"{ROOT}/solutions/enterprise-content/index.html", html)

    # OpenText detail pages
    oc_details = [
        ("OpenText Extended ECM", "Symphony-orchestrated content management across SAP, Salesforce, and Microsoft. BCS's ASI approach transforms ECM from passive storage to autonomous, Anugal-governed content operations.",
         [{"title": "Symphony-Orchestrated SAP Integration", "desc": "Bi-directional content linking with SAP business objects — Symphony automates content lifecycle operations across purchase orders, invoices, and contracts."},
          {"title": "Salesforce Integration", "desc": "Embed content management within Salesforce records — with deKorvai ensuring metadata quality and Symphony orchestrating cross-system document workflows."},
          {"title": "Microsoft 365 Integration", "desc": "Seamless collaboration through Teams, SharePoint, and Outlook with Anugal-governed content lifecycle and access policies."},
          {"title": "Anugal Compliance & Governance", "desc": "Automated retention policies and legal holds governed by Anugal — with Symphony orchestrating audit trail collection and compliance workflows autonomously."}],
         "opentext extended ecm for sap, content management integration, enterprise content governance, agentic system integrator"),
        ("OpenText Core Archive", "Cloud-native archiving with deKorvai-validated data quality and Symphony-orchestrated retention cycles. BCS's ASI approach delivers autonomous, audit-ready archive operations.",
         [{"title": "Symphony-Managed Cloud Archiving", "desc": "Scalable cloud storage with Symphony-orchestrated automated tiering, retention management, and cost optimization operations."},
          {"title": "deKorvai SAP Data Archiving", "desc": "Archive SAP transaction data with deKorvai-validated integrity — maintaining full query access for audits with guaranteed data quality."},
          {"title": "Autonomous Compliance", "desc": "Symphony-orchestrated policy-driven retention with automated legal holds, disposition workflows, and near-zero touch compliance management."},
          {"title": "Orchestrated Migration", "desc": "Symphony-managed migration from on-prem Info Archive to cloud-native Core Archive with deKorvai-validated zero data loss."}],
         "opentext core archive for sap, information archive migration, data archiving compliance, agentic system integrator"),
        ("OpenText Info Archive", "Compliant data archiving and application decommissioning with deKorvai-validated data integrity and Symphony-orchestrated retention workflows for autonomous compliance.",
         [{"title": "Symphony-Managed Decommissioning", "desc": "Retire legacy systems with Symphony orchestrating the full decommissioning lifecycle while preserving audit-ready data access."},
          {"title": "deKorvai-Validated Data Archive", "desc": "Archive database records with deKorvai ensuring data quality, integrity, and full query capabilities across all archived content."},
          {"title": "Unstructured Content", "desc": "Long-term storage with deKorvai-driven metadata validation and Symphony-managed retrieval workflows for documents, emails, and files."},
          {"title": "Autonomous Compliance Reporting", "desc": "Symphony-orchestrated reporting for retention compliance, Anugal-governed access audits, and automated data disposition tracking."}],
         "opentext infoarchive, compliant data archiving, legacy application retirement, agentic system integrator"),
        ("OpenText Capture", "AI-driven OCR and data extraction with deKorvai quality validation and Symphony-orchestrated classification workflows — transforming capture from manual processing to autonomous document operations.",
         [{"title": "Intelligent OCR", "desc": "AI-powered optical character recognition with deKorvai-validated output ensuring 99%+ accuracy for structured and unstructured documents."},
          {"title": "Symphony-Orchestrated Classification", "desc": "ML-based auto-classification with Symphony routing documents to correct workflows — evolving from rule-based to ambient autonomous classification."},
          {"title": "deKorvai Data Extraction", "desc": "Automated field extraction from invoices, contracts, and forms — deKorvai validates extracted data against enterprise quality rules."},
          {"title": "Autonomous Workflow Integration", "desc": "Symphony-managed handoff to SAP, OpenText ECM, or any downstream system — near-zero touch document processing pipelines."}],
         "opentext intelligent capture, document imaging automation, ai document processing, agentic system integrator"),
        ("OpenText Process Automation", "Low-code workflow orchestration amplified by Symphony's control plane — transforming AppWorks processes into autonomous, cross-system content operations with near-zero touch execution.",
         [{"title": "Low-Code Builder + Symphony", "desc": "Visual workflow designer with Symphony orchestrating complex multi-system operations beyond what low-code alone can achieve."},
          {"title": "Agentic Case Management", "desc": "Dynamic case handling with Symphony-orchestrated adaptive workflows — evolving from rule-based to ambient autonomous case resolution."},
          {"title": "Symphony Integration Hub", "desc": "Symphony's orchestration control plane connecting AppWorks to SAP, Salesforce, and 400+ automation use cases."},
          {"title": "Process Analytics", "desc": "Real-time dashboards with deKorvai-validated process data — Symphony tracks performance, bottlenecks, and SLA compliance autonomously."}],
         "opentext appworks implementation, low code process automation, workflow orchestration, agentic system integrator"),
        ("OpenText Digital Asset Management", "Centralized brand asset governance with Symphony-orchestrated multichannel publishing and Anugal-governed access — autonomous asset operations at enterprise scale.",
         [{"title": "Asset Library", "desc": "Centralized repository with Anugal-governed access control and deKorvai-validated metadata across all brand assets."},
          {"title": "Anugal Brand Governance", "desc": "Anugal-governed approval workflows, usage rights management, and automated access reviews for brand guideline enforcement."},
          {"title": "Symphony-Orchestrated Publishing", "desc": "Automated format conversion and distribution across web, print, social, and mobile channels — Symphony manages the entire publishing pipeline."},
          {"title": "AI-Powered Tagging", "desc": "Automatic metadata enrichment with deKorvai quality validation — ensuring AI-generated tags meet enterprise metadata standards."}],
         "opentext digital asset management, media management implementation, brand asset governance, agentic system integrator"),
        ("OpenText RightFax", "Symphony-automated secure document exchange and fax operations for regulated industries — achieving near-zero touch compliance with Anugal-governed audit trails.",
         [{"title": "Secure Fax Server", "desc": "Enterprise fax infrastructure with Anugal-governed encryption, Symphony-managed audit trails, and autonomous compliance controls."},
          {"title": "Symphony ERP Integration", "desc": "Symphony-orchestrated faxing from SAP, Oracle, and business applications — fully autonomous document exchange without manual intervention."},
          {"title": "Cloud Fax", "desc": "Hybrid cloud deployment with Symphony-managed infrastructure operations reducing costs while maintaining Anugal-governed security."},
          {"title": "Autonomous Regulatory Compliance", "desc": "Symphony-orchestrated HIPAA, SOX compliance with Anugal access governance and deKorvai-validated document integrity."}],
         "opentext rightfax services, secure fax automation, electronic document exchange, agentic system integrator"),
        ("OpenText Content Hub", "Cloud content platform with deKorvai-driven metadata quality and Symphony-orchestrated lifecycle automation — transforming content collaboration into autonomous, governed operations.",
         [{"title": "Content Aggregation", "desc": "Unified access across repositories and enterprise applications — Symphony orchestrates cross-system content discovery and retrieval workflows."},
          {"title": "deKorvai Metadata Management", "desc": "deKorvai-powered metadata framework ensuring intelligent search, classification, and governance quality across all content types."},
          {"title": "Anugal-Governed Collaboration", "desc": "Real-time co-authoring with Anugal-managed access controls, external sharing governance, and identity lifecycle automation."},
          {"title": "Symphony Lifecycle Automation", "desc": "Symphony-orchestrated content lifecycle from creation through archival — autonomous, policy-driven governance with near-zero touch operations."}],
         "opentext content hub, cloud content management, digital asset lifecycle, agentic system integrator"),
        ("OpenText Exstream", "Symphony-orchestrated omnichannel customer communications with deKorvai-validated templates and near-zero touch batch generation — autonomous communication operations at enterprise scale.",
         [{"title": "Template Design", "desc": "Business-user template editor with deKorvai-validated data bindings — ensuring personalized communications use clean, governed customer data."},
          {"title": "Symphony Batch Operations", "desc": "Symphony-orchestrated high-volume batch processing for statements and invoices — autonomous scheduling, execution, and error recovery."},
          {"title": "Omnichannel Output", "desc": "Deliver via print, email, SMS, web portal, and archive — Symphony orchestrates cross-channel delivery with near-zero touch operations."},
          {"title": "Autonomous Compliance Controls", "desc": "Symphony-managed version control, Anugal-governed approval workflows, and autonomous audit trail generation for regulated communications."}],
         "opentext exstream implementation, customer communications automation, personalized document output, agentic system integrator"),
        ("OpenText Documentum", "Regulated content management with Symphony-orchestrated workflows, Anugal access governance, and deKorvai-validated document integrity — autonomous compliance for life sciences and manufacturing.",
         [{"title": "Document Management", "desc": "Enterprise-scale repository with deKorvai-validated metadata, version control, and Symphony-orchestrated lifecycle management."},
          {"title": "Symphony Workflow Automation", "desc": "xCP-based process automation enhanced by Symphony's orchestration control plane — autonomous approvals, reviews, and regulated document workflows."},
          {"title": "D2 Smart View + Anugal", "desc": "Modern web client with Anugal-governed role-based access — configurable smart views with identity-driven content visibility."},
          {"title": "Autonomous Regulated Compliance", "desc": "Symphony-orchestrated GxP, FDA 21 CFR Part 11, and ISO compliance — autonomous control monitoring, evidence collection, and audit readiness."}],
         "opentext documentum services, document workflow automation, regulated content management, agentic system integrator"),
    ]

    for item in oc_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Enterprise Content", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Solutions", "../../index.html#solutions"), ("Enterprise Content", "index.html"), (item[0], None)], content, canonical_path=f"solutions/enterprise-content/{slug}.html")
        write_page(f"{ROOT}/solutions/enterprise-content/{slug}.html", html)


    # --- Data & Analytics Solutions ---

    data_analytics_solutions = [
        {"title": "SAP BW/4HANA", "href": "sap-bw-4hana.html", "desc": "Next-generation SAP data warehousing — real-time analytics, simplified data modeling, and native HANA optimization for enterprise reporting and planning."},
        {"title": "SAP Datasphere", "href": "sap-datasphere.html", "desc": "Unified data fabric connecting SAP and non-SAP sources — federated data access, replication services, and business semantics for cross-platform analytics."},
        {"title": "SAP Business Data Cloud", "href": "sap-business-data-cloud.html", "desc": "SAP's managed data-as-a-service offering combining Datasphere with curated business content — pre-built data products and cross-enterprise analytics."},
        {"title": "Azure Data Platform", "href": "azure-data-platform.html", "desc": "Azure Synapse Analytics, Data Factory, Databricks, and Azure Data Lake — enterprise-scale cloud analytics with native SAP integration and deKorvai quality governance."},
        {"title": "AWS Data Platform", "href": "aws-data-platform.html", "desc": "Amazon Redshift, Glue, Lake Formation, EMR, and Athena — scalable data lake and warehouse architecture with Symphony-orchestrated pipelines and deKorvai validation."},
        {"title": "GCP Data Platform", "href": "gcp-data-platform.html", "desc": "Google BigQuery, Dataflow, Dataproc, and Cloud Composer — serverless analytics at scale with deKorvai-governed data quality and Symphony-automated orchestration."},
    ]

    content = l1_landing("Data & Analytics", "Solutions", "Enterprise data platforms from the World's First Agentic System Integrator. SAP BW/4HANA, SAP Datasphere, SAP BDC, Azure, AWS, and GCP data platforms — unified with Symphony orchestration and deKorvai data quality.", "BCS delivers enterprise data platform solutions spanning SAP and hyperscaler ecosystems. Whether your data strategy runs on SAP BW/4HANA and Datasphere, Azure Synapse and Databricks, AWS Redshift and Lake Formation, or Google BigQuery — we architect, implement, and operate data platforms that power your analytics and AI initiatives. deKorvai ensures data quality at every layer. Symphony orchestrates cross-platform data flows. The result: trusted data, accessible everywhere.", data_analytics_solutions, related_platforms=["deKorvai", "Symphony"])
    html = page_template("Data & Analytics Solutions", "Enterprise data platform solutions — SAP BW/4HANA, Datasphere, BDC, Azure Synapse, AWS Redshift, GCP BigQuery by BCS.", "SAP BW, SAP Datasphere, SAP BDC, Azure Synapse, AWS Redshift, GCP BigQuery, data platform, data analytics, enterprise data", [("Solutions", "../../index.html#solutions"), ("Data & Analytics", None)], content, canonical_path="solutions/data-analytics/index.html")
    write_page(f"{ROOT}/solutions/data-analytics/index.html", html)

    data_analytics_details = [
        ("SAP BW/4HANA", "Next-generation SAP data warehousing built natively on SAP HANA — simplified data modeling, real-time analytics, mixed workloads, and Symphony-orchestrated data pipeline management for enterprise reporting.",
         [{"title": "BW/4HANA Implementation", "desc": "Greenfield SAP BW/4HANA implementation with optimized data models, LSA++ architecture, and deKorvai-validated data loading from day one."},
          {"title": "BW to BW/4HANA Migration", "desc": "Symphony-orchestrated migration from legacy BW to BW/4HANA — automated object conversion, deKorvai data validation at every stage, and minimal business disruption."},
          {"title": "Composite Provider & Open ODS", "desc": "Modern data modeling with Composite Providers, Open ODS Views, and Advanced DSOs — optimized for mixed OLAP/OLTP workloads on HANA."},
          {"title": "BW/4HANA & Datasphere Integration", "desc": "Seamless integration between BW/4HANA and SAP Datasphere — exposing BW models as Datasphere assets for cross-platform federation and analytics."}],
         "SAP BW/4HANA, BW migration, SAP data warehouse, HANA analytics, BW/4HANA implementation, agentic system integrator"),
        ("SAP Datasphere", "SAP's unified data fabric for federated data access across SAP and non-SAP landscapes — data replication, federation, transformation, and business semantics with deKorvai-governed quality.",
         [{"title": "Datasphere Implementation", "desc": "End-to-end SAP Datasphere setup — spaces, connections, data builders, and business layer configuration with deKorvai quality governance embedded from the start."},
          {"title": "Data Federation & Replication", "desc": "Connect SAP S/4HANA, BW/4HANA, HANA Cloud, and third-party sources via federation and replication — real-time and scheduled data access without data duplication."},
          {"title": "Business Semantics & Modeling", "desc": "Business layer modeling with analytical datasets, dimensions, and fact models — creating governed, reusable data products for self-service analytics consumption."},
          {"title": "Datasphere & Hyperscaler Integration", "desc": "Connect Datasphere to Azure, AWS, and GCP data lakes — enabling cross-cloud analytics while maintaining SAP business context and deKorvai quality standards."}],
         "SAP Datasphere, data federation, data fabric, SAP analytics, data replication, business semantics, agentic system integrator"),
        ("SAP Business Data Cloud", "SAP's managed data-as-a-service solution combining Datasphere with curated SAP business content — pre-built data products, cross-enterprise analytics, and accelerated time-to-insight.",
         [{"title": "BDC Setup & Configuration", "desc": "SAP Business Data Cloud provisioning with pre-configured business content packages, data product catalog setup, and deKorvai quality monitoring."},
          {"title": "Business Content Activation", "desc": "Activate and customize SAP-curated business content for finance, supply chain, procurement, and HR — pre-built data models ready for analytics consumption."},
          {"title": "Cross-Enterprise Data Products", "desc": "Build and share governed data products across business units — standardized KPIs, shared dimensions, and consistent business definitions across the enterprise."},
          {"title": "BDC & Third-Party Integration", "desc": "Extend BDC with non-SAP data from cloud platforms, CRM, and operational systems — creating a complete enterprise data mesh with deKorvai quality governance."}],
         "SAP Business Data Cloud, SAP BDC, data products, business content, managed data service, agentic system integrator"),
        ("Azure Data Platform", "Enterprise data analytics on Microsoft Azure — Synapse Analytics, Data Factory, Databricks, and Azure Data Lake with Symphony-orchestrated pipelines and deKorvai-governed data quality.",
         [{"title": "Azure Synapse Analytics", "desc": "Unified analytics workspace combining data warehousing, big data, and data integration — serverless and dedicated query pools with deKorvai quality monitoring."},
          {"title": "Azure Data Factory", "desc": "Symphony-orchestrated data integration and ETL/ELT pipelines — connecting SAP, Salesforce, and 90+ data sources with deKorvai quality gates at every stage."},
          {"title": "Azure Databricks", "desc": "Lakehouse architecture on Azure Databricks — data engineering, ML model training, and real-time analytics with deKorvai-validated data feeding trusted AI workloads."},
          {"title": "Azure Data Lake & Purview", "desc": "Scalable data lake on Azure Data Lake Storage Gen2 with Microsoft Purview data governance — cataloging, classification, and access policies across the data estate."}],
         "Azure Synapse, Azure Data Factory, Databricks, Azure Data Lake, cloud analytics, Microsoft data platform, agentic system integrator"),
        ("AWS Data Platform", "Scalable data analytics on Amazon Web Services — Redshift, Glue, Lake Formation, and EMR with Symphony-orchestrated data workflows and deKorvai-powered quality validation.",
         [{"title": "Amazon Redshift", "desc": "Cloud data warehouse deployment with Redshift Serverless and provisioned clusters — optimized for SAP data analytics with deKorvai-validated loading and query performance tuning."},
          {"title": "AWS Glue & Lake Formation", "desc": "Serverless ETL with AWS Glue and governed data lake on Lake Formation — Symphony-orchestrated crawlers, jobs, and security policies with deKorvai quality profiling."},
          {"title": "Amazon EMR & Athena", "desc": "Big data processing with EMR (Spark, Hive, Presto) and serverless querying with Athena — cost-effective analytics on data lakes with deKorvai-governed data quality."},
          {"title": "AWS Data Integration", "desc": "Connect SAP, Salesforce, and enterprise systems to AWS data platforms — Symphony-orchestrated real-time and batch ingestion with deKorvai validation at source and target."}],
         "AWS Redshift, AWS Glue, Lake Formation, Amazon EMR, cloud data warehouse, AWS analytics, agentic system integrator"),
        ("GCP Data Platform", "Enterprise analytics on Google Cloud — BigQuery, Dataflow, Dataproc, and Cloud Composer with Symphony-automated orchestration and deKorvai-governed data quality at scale.",
         [{"title": "Google BigQuery", "desc": "Serverless enterprise data warehouse — multi-petabyte analytics with BigQuery ML, BI Engine, and deKorvai-validated data quality for trusted business intelligence."},
          {"title": "Dataflow & Dataproc", "desc": "Stream and batch data processing with Dataflow (Apache Beam) and Dataproc (Spark/Hadoop) — Symphony-orchestrated pipelines with deKorvai quality checkpoints."},
          {"title": "Cloud Composer", "desc": "Managed Apache Airflow for workflow orchestration — Symphony-integrated DAG management, monitoring, and automated pipeline recovery across GCP services."},
          {"title": "GCP Data Integration", "desc": "Connect SAP and enterprise systems to GCP — Datastream for CDC, Data Fusion for visual ETL, and BigQuery connectors with deKorvai quality governance throughout."}],
         "GCP BigQuery, Dataflow, Dataproc, Cloud Composer, Google Cloud analytics, serverless data warehouse, agentic system integrator"),
    ]

    for item in data_analytics_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Data & Analytics", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Solutions", "../../index.html#solutions"), ("Data & Analytics", "index.html"), (item[0], None)], content, canonical_path=f"solutions/data-analytics/{slug}.html")
        write_page(f"{ROOT}/solutions/data-analytics/{slug}.html", html)


    # --- Agentic As A Service Solutions ---

    aaas_solutions = [
        {"title": "Agentic Assessment & Strategy", "href": "agentic-assessment-and-strategy.html", "desc": "Identify and prioritize enterprise processes ripe for agentic automation — from order-to-cash and procure-to-pay to month-end close and IT operations."},
        {"title": "Agent Design & Development", "href": "agent-design-and-development.html", "desc": "Custom AI agent development using Symphony's orchestration framework — rule-based, conversational, and ambient autonomous agents tailored to your enterprise processes."},
        {"title": "Orchestration Platform Deployment", "href": "orchestration-platform-deployment.html", "desc": "End-to-end deployment of Symphony orchestration across SAP, Salesforce, and cloud environments — from pilot use case to enterprise-wide autonomous operations."},
        {"title": "Agentic Integration Services", "href": "agentic-integration-services.html", "desc": "Connect AI agents to your enterprise systems — SAP, Salesforce, ServiceNow, Workday, and custom APIs with Symphony-managed cross-platform orchestration."},
        {"title": "Agentic Operations & Monitoring", "href": "agentic-operations-and-monitoring.html", "desc": "Ongoing management of autonomous operations — Symphony-powered observability, agent performance tuning, exception management, and continuous optimization."},
        {"title": "Tri-Modal Intelligence Enablement", "href": "tri-modal-intelligence-enablement.html", "desc": "Evolve your operations through BCS's three intelligence modalities — Rule-Based Orchestration, Conversational Agentic (AI + human), and Ambient Agentic (fully autonomous)."},
    ]

    content = l1_landing("Agentic As A Service", "Solutions", "Enterprise agentic automation from the World's First Agentic System Integrator. We design, build, deploy, and operate AI agents that automate your enterprise processes — from assessment to fully autonomous operations.", "BCS delivers Agentic As A Service — a complete offering for enterprises that want AI agents automating their operations without building the capability in-house. We bring Symphony's orchestration control plane, pre-built agent patterns for 400+ enterprise use cases, and the tri-modal intelligence framework that evolves operations from rule-based automation to fully autonomous AI. Whether it's automating SAP operations, orchestrating cross-platform workflows, or building custom AI agents — BCS delivers it as a managed service.", aaas_solutions, related_platforms=["Symphony", "Anugal", "deKorvai"])
    html = page_template("Agentic As A Service", "Agentic automation as a managed service — AI agent design, orchestration deployment, and autonomous operations by BCS.", "agentic as a service, AI agents, enterprise automation, orchestration, Symphony, autonomous operations, agentic system integrator, AaaS", [("Solutions", "../../index.html#solutions"), ("Agentic As A Service", None)], content, canonical_path="solutions/agentic-as-a-service/index.html")
    write_page(f"{ROOT}/solutions/agentic-as-a-service/index.html", html)

    aaas_details = [
        ("Agentic Assessment & Strategy", "Identify and prioritize enterprise processes ripe for agentic automation. We assess your operations landscape, quantify automation potential, and deliver a phased roadmap from quick-win rule-based orchestration to fully autonomous AI operations.",
         [{"title": "Process Mining & Automation Scoring", "desc": "Analyze your enterprise processes across SAP, Salesforce, and operations workflows — scoring each for agentic automation potential based on volume, complexity, exception rates, and business impact."},
          {"title": "Orchestration Density Analysis", "desc": "Measure your current orchestration density (automation per process per FTE) and model the target state — quantifying headcount reallocation, cost reduction, and throughput gains."},
          {"title": "Tri-Modal Roadmap", "desc": "Phased roadmap evolving operations through three modalities — starting with Rule-Based Orchestration for immediate ROI, progressing to Conversational Agentic, and ultimately achieving Ambient Agentic autonomy."},
          {"title": "Business Case & ROI Model", "desc": "Detailed ROI projection for each agentic use case — comparing current manual costs against Symphony-orchestrated autonomous operations with payback period and ongoing savings."}],
         "agentic assessment, automation strategy, orchestration density, process mining, enterprise automation roadmap, agentic system integrator"),
        ("Agent Design & Development", "Custom AI agent development using Symphony's orchestration framework — from single-task rule-based agents to multi-step conversational agents to fully autonomous ambient agents that handle enterprise processes end-to-end.",
         [{"title": "Rule-Based Agent Development", "desc": "Deterministic agents for high-volume, well-defined processes — invoice matching, payment reconciliation, system monitoring alerts, and routine SAP transaction processing with guaranteed accuracy."},
          {"title": "Conversational Agentic Development", "desc": "AI + human collaboration agents — handling complex scenarios like customer dispute resolution, procurement exceptions, and S/4HANA migration decisions where AI proposes and humans approve."},
          {"title": "Ambient Agentic Development", "desc": "Fully autonomous agents for end-to-end process execution — month-end close orchestration, autonomous incident resolution, proactive supply chain optimization, and self-healing IT operations."},
          {"title": "Agent Testing & Validation", "desc": "Comprehensive agent testing with deKorvai-validated test data, scenario simulation, edge case validation, and production-readiness certification before autonomous deployment."}],
         "AI agent development, agentic automation, rule-based agents, conversational AI, autonomous agents, Symphony agents, agentic system integrator"),
        ("Orchestration Platform Deployment", "End-to-end deployment of Symphony's orchestration control plane across your enterprise — from single pilot use case to organization-wide autonomous operations spanning SAP, Salesforce, and cloud environments.",
         [{"title": "Symphony Pilot Deployment", "desc": "Rapid 6-8 week pilot deploying Symphony on a high-impact use case — proving autonomous operations value with measurable KPIs before scaling enterprise-wide."},
          {"title": "Enterprise Symphony Rollout", "desc": "Phased enterprise deployment of Symphony across departments and business processes — standardized orchestration patterns, governance frameworks, and change management."},
          {"title": "Anugal Security Integration", "desc": "Anugal-governed access controls for all agentic operations — ensuring AI agents operate within defined security boundaries with full audit trails and compliance enforcement."},
          {"title": "deKorvai Data Enablement", "desc": "deKorvai integration ensuring agents operate on clean, validated data — profiling, quality scoring, and scrambling for non-production agent testing environments."}],
         "Symphony deployment, orchestration platform, agentic operations, enterprise automation deployment, pilot to production, agentic system integrator"),
        ("Agentic Integration Services", "Connect AI agents to your enterprise ecosystem — Symphony-orchestrated integration with SAP, Salesforce, ServiceNow, Workday, and any system via APIs, events, and middleware.",
         [{"title": "SAP Agentic Connectors", "desc": "Pre-built Symphony connectors for SAP S/4HANA, ECC, BW, Ariba, SuccessFactors, and CPI — enabling AI agents to read, write, and orchestrate SAP transactions autonomously."},
          {"title": "Salesforce & Agentforce Integration", "desc": "Symphony-Agentforce integration bridging SAP and Salesforce — enabling cross-platform autonomous operations where Salesforce agents trigger SAP workflows and vice versa."},
          {"title": "ServiceNow & ITSM Integration", "desc": "Connect Symphony agents to ServiceNow for autonomous IT service management — ticket creation, routing, resolution, and change management with self-healing capabilities."},
          {"title": "Custom API & Event Integration", "desc": "Symphony-managed integration with any REST/SOAP/GraphQL API or event-driven system — Kafka, RabbitMQ, Azure Event Hub, and AWS EventBridge for real-time agentic workflows."}],
         "agentic integration, SAP integration, Salesforce Agentforce, ServiceNow automation, API orchestration, enterprise integration, agentic system integrator"),
        ("Agentic Operations & Monitoring", "Ongoing management of your autonomous operations — Symphony-powered observability, agent performance dashboards, exception management, SLA monitoring, and continuous optimization.",
         [{"title": "Agentic Operations Center", "desc": "Centralized monitoring of all autonomous operations — real-time dashboards showing agent health, process throughput, exception rates, and orchestration density metrics across the enterprise."},
          {"title": "Exception Management", "desc": "Intelligent exception handling with tri-modal escalation — agents auto-resolve known patterns, escalate ambiguous cases to human-AI collaboration, and learn from each resolution to expand autonomy."},
          {"title": "Performance Optimization", "desc": "Continuous agent performance tuning — analyzing execution patterns, identifying bottlenecks, optimizing orchestration flows, and expanding autonomous coverage based on operational data."},
          {"title": "SLA & Compliance Monitoring", "desc": "Automated SLA tracking and compliance monitoring for all agentic operations — Anugal-governed audit trails, regulatory reporting, and governance dashboards for leadership."}],
         "agentic operations, autonomous monitoring, agent performance, exception management, SLA monitoring, operations center, agentic system integrator"),
        ("Tri-Modal Intelligence Enablement", "Evolve your enterprise operations through BCS's three intelligence modalities — a structured journey from rule-based automation to human-AI collaboration to fully autonomous AI operations.",
         [{"title": "Modality 1: Rule-Based Orchestration", "desc": "Foundation layer — deterministic automation for well-defined, repeatable processes. Symphony executes predefined workflows with 100% predictability, handling high-volume transactions across SAP and enterprise systems."},
          {"title": "Modality 2: Conversational Agentic", "desc": "Collaboration layer — AI agents that reason about complex scenarios and propose actions for human approval. Ideal for exceptions, edge cases, and high-stakes decisions where AI augments human judgment."},
          {"title": "Modality 3: Ambient Agentic", "desc": "Autonomy layer — fully autonomous AI operations where agents independently manage end-to-end enterprise processes, self-heal issues, and continuously optimize without human intervention."},
          {"title": "Maturity Assessment & Evolution", "desc": "Assess your current position on the tri-modal maturity scale and get a personalized evolution roadmap — with clear milestones, readiness criteria, and success metrics for each modality transition."}],
         "tri-modal intelligence, agentic maturity, rule-based orchestration, conversational AI, ambient autonomous, enterprise AI evolution, agentic system integrator"),
    ]

    for item in aaas_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Agentic As A Service", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Solutions", "../../index.html#solutions"), ("Agentic As A Service", "index.html"), (item[0], None)], content, canonical_path=f"solutions/agentic-as-a-service/{slug}.html")
        write_page(f"{ROOT}/solutions/agentic-as-a-service/{slug}.html", html)


    # --- 4. SERVICES PAGES ---

    # SAP Services
    sap_svc = [
        {"title": "BTP Custom App Development", "href": "btp-custom-app-development.html", "desc": "Design and build custom applications on SAP Business Technology Platform — side-by-side extensions, Fiori apps, and cloud-native microservices using CAP and RAP."},
        {"title": "SAP Joule Enabling", "href": "sap-joule-enabling.html", "desc": "Activate and configure SAP's AI copilot Joule across your SAP landscape — S/4HANA, BTP, SuccessFactors — transforming how users interact with enterprise data."},
        {"title": "Assessment Services", "href": "assessment-services.html", "desc": "RISE Assessment, Data Volume Assessment, and Discovery for Implementations — structured evaluations for SAP S/4HANA readiness and transformation planning."},
        {"title": "SAP PO to CPI Migration", "href": "sap-po-to-cpi-migration.html", "desc": "End-to-end migration from SAP Process Orchestration to SAP Integration Suite — automated interface assessment, mapping conversion, and zero-disruption cutover."},
        {"title": "SAP Consulting", "href": "sap-consulting.html", "desc": "ASI-powered business process assessment, architecture blueprinting, and transformation roadmaps embedding Symphony orchestration from day one."},
        {"title": "SAP Implementation", "href": "sap-implementation.html", "desc": "Full lifecycle delivery with Symphony-orchestrated cutover, deKorvai-validated data migration, and Anugal-governed access from go-live."},
        {"title": "SAP Integration", "href": "sap-integration.html", "desc": "Symphony-orchestrated integration connecting SAP with Salesforce, OpenText, and any application — autonomous, self-healing connectivity."},
        {"title": "SAP S/4HANA Migrations", "href": "sap-s-4hana-migrations.html", "desc": "Symphony-orchestrated migrations with deKorvai data validation — greenfield, brownfield, and selective approaches with near-zero touch cutover."},
        {"title": "SAP Rollout", "href": "sap-rollout.html", "desc": "Multi-country rollout with Symphony-managed parallel deployment, Anugal-governed localized access, and orchestration density scaling."},
        {"title": "SAP Licenses", "href": "sap-licenses.html", "desc": "Symphony License Manager for autonomous license tracking, usage analytics, and cost optimization — orchestration, not spreadsheets."},
        {"title": "SAP Fiori", "href": "sap-fiori.html", "desc": "User experience enablement with Symphony-optimized performance, embedded analytics, and tri-modal intelligence-ready UI design."},
        {"title": "SAP Change Management", "href": "sap-change-management.html", "desc": "OCM methodology aligned with BCS's tri-modal intelligence adoption model — from rule-based to conversational to ambient operations."},
        {"title": "SAP Functional Customization", "href": "sap-functional-customization.html", "desc": "Modular enhancements across FI/CO, MM, SD, PP, and HR — with Symphony-orchestrated configuration management and deKorvai validation."},
        {"title": "SAP Technical Configuration", "href": "sap-technical-configuration.html", "desc": "Symphony-integrated BTP extensions, performance tuning, and autonomous landscape governance with near-zero touch operations."},
        {"title": "SAP Test Automation", "href": "sap-test-automation.html", "desc": "Symphony-orchestrated regression and UAT automation — autonomous test execution, quality dashboards, and early defect containment."},
        {"title": "SAP Process Automation", "href": "sap-functional-process-automation.html", "desc": "Symphony-driven autonomous automation of FI/CO, MM, SD, and PP processes — near-zero touch operations across 400+ use cases."},
        {"title": "SAP Managed Services", "href": "sap-managed-services.html", "desc": "Symphony-powered 24x7 managed operations with autonomous monitoring, self-healing workflows, and orchestration-first SLA governance."},
    ]

    content = l1_landing("SAP Services", "Services", "End-to-end SAP expertise from the Agentic System Integrator. Symphony-orchestrated delivery, deKorvai-validated migrations, and Anugal-governed access — achieving near-zero touch operations, not just project completion.", "BCS delivers the full spectrum of SAP services — but as the Agentic System Integrator, we go beyond consulting, implementation, and migration. We embed Symphony orchestration, deKorvai data quality, and Anugal identity governance into every engagement, reducing effort by up to 85% through orchestration density. The result: autonomous operations that scale without adding consultants — near-zero touch SAP from day one.", sap_svc, related_platforms=["Symphony", "deKorvai", "Anugal"])
    html = page_template("SAP Services", "End-to-end SAP consulting, implementation, and managed services by BCS", "sap consulting partner, enterprise sap services, sap implementation expert", [("Services", "../../index.html#services"), ("SAP Services", None)], content, canonical_path="solutions/sap-services/index.html")
    write_page(f"{ROOT}/solutions/sap-services/index.html", html)

    sap_svc_details = [
        ("SAP Consulting", "ASI-powered business process assessment, architecture blueprinting, and roadmap definition. BCS embeds Symphony orchestration and deKorvai data quality into every advisory engagement — planning for autonomous operations, not just implementation.",
         [{"title": "Process Assessment", "desc": "Comprehensive analysis with Symphony-informed automation opportunity mapping — identifying processes ready for near-zero touch operations."},
          {"title": "ASI Architecture Blueprint", "desc": "Target-state architecture embedding Symphony orchestration, deKorvai data quality, and Anugal governance from the design phase."},
          {"title": "Orchestration-First Roadmap", "desc": "Phased transformation roadmap prioritizing orchestration density — building platforms that scale operations, not consultant headcount."},
          {"title": "Value Mapping", "desc": "Business case with ASI-specific ROI projections — quantifying the value of near-zero touch operations and orchestration density vs. traditional SI models."}],
         "sap consulting services, erp advisory and roadmap planning, agentic system integrator"),
        ("SAP Implementation", "Full lifecycle delivery with Symphony-orchestrated cutover, deKorvai-validated data migration, and Anugal-governed access — BCS's ASI approach ensures autonomous operations from go-live.",
         [{"title": "Agile Delivery", "desc": "Sprint-based implementation with Symphony-orchestrated testing, deKorvai-validated data, and continuous quality governance."},
          {"title": "Template Library", "desc": "Pre-configured industry templates with embedded Symphony orchestration patterns and deKorvai data quality rules."},
          {"title": "Symphony-Orchestrated Cutover", "desc": "Automated cutover with Symphony managing migration sequences, deKorvai validating data integrity, and near-zero touch execution."},
          {"title": "Go-Live & Autonomous Operations", "desc": "Comprehensive training aligned with tri-modal intelligence adoption — transitioning users from rule-based to ambient autonomous operations."}],
         "sap implementation partner, enterprise erp rollout, agentic system integrator"),
        ("SAP Integration", "Symphony-orchestrated integration connecting SAP with Salesforce, OpenText, and any enterprise system — autonomous, self-healing connectivity that scales through orchestration density.",
         [{"title": "Symphony-Orchestrated APIs", "desc": "RESTful API design managed by Symphony's orchestration control plane — autonomous monitoring, error recovery, and scaling."},
          {"title": "Cross-Platform Orchestration", "desc": "Symphony-managed integration across SAP PI/PO, CPI, MuleSoft — a unified orchestration layer for all middleware and direct integrations."},
          {"title": "Near-Zero Touch Sync", "desc": "Event-driven integration with Symphony-orchestrated data consistency and deKorvai-validated transformations across systems."},
          {"title": "Autonomous Governance", "desc": "Symphony-managed integration monitoring with self-healing error recovery, Anugal-governed access policies, and autonomous compliance."}],
         "sap integration services, hybrid erp integration, agentic system integrator"),
        ("SAP S/4HANA Migrations", "Symphony-orchestrated migrations with deKorvai-validated data readiness — greenfield, brownfield, and selective approaches achieving near-zero touch cutover execution.",
         [{"title": "Symphony Migration Assessment", "desc": "Landscape analysis with Symphony-powered custom code scanning, deKorvai data readiness assessment, and automated effort estimation."},
          {"title": "Greenfield + Symphony", "desc": "Net-new implementation with Symphony-orchestrated data migration and deKorvai-validated clean data — autonomous post-go-live operations from day one."},
          {"title": "Brownfield Conversion", "desc": "System conversion with Symphony-managed DMO/SUM tooling, preserving history while enabling autonomous operations post-migration."},
          {"title": "Selective Migration", "desc": "Hybrid approach with deKorvai-validated data selection and Symphony-orchestrated selective migration — greenfield cleanliness with brownfield data preservation."}],
         "s4hana migration services, erp modernization consulting, agentic system integrator"),
        ("SAP Rollout", "Symphony-managed multi-country rollout with orchestration density enabling parallel deployments, Anugal-governed localized access, and near-zero touch scaling across regions.",
         [{"title": "Template Governance", "desc": "Global template with Symphony-managed controlled local extensions — orchestration ensures consistency while enabling country-specific customization."},
          {"title": "Anugal-Governed Localization", "desc": "Country-specific configurations with Anugal-governed access policies ensuring regulatory compliance per local requirements."},
          {"title": "Symphony Parallel Deployment", "desc": "Symphony-orchestrated multi-wave rollout enabling simultaneous deployments across regions — orchestration density, not consultant armies."},
          {"title": "Tri-Modal Change Management", "desc": "Localized training aligned with BCS's tri-modal intelligence model — preparing users for the journey from rule-based to ambient operations."}],
         "sap rollout services, global erp deployment, agentic system integrator"),
        ("SAP Licenses", "Symphony License Manager for autonomous license tracking, usage analytics, and cost optimization — replacing manual spreadsheet governance with orchestrated, near-zero touch license operations.",
         [{"title": "Automated License Assessment", "desc": "Symphony-powered comprehensive audit of SAP license usage with autonomous entitlement analysis and optimization recommendations."},
          {"title": "Orchestration-Driven Optimization", "desc": "Symphony analyzes actual usage patterns and automatically recommends right-sizing — orchestration density replaces manual license reviews."},
          {"title": "Autonomous Audit Management", "desc": "Symphony-managed proactive audit preparation with automated evidence collection, anomaly detection, and compliance reporting."},
          {"title": "Symphony License Manager", "desc": "Continuous, autonomous license tracking and compliance monitoring — the orchestration control plane for your SAP license estate."}],
         "sap license management, software asset optimization, symphony license manager"),
        ("SAP Fiori", "User experience enablement designed for BCS's tri-modal intelligence journey — from rule-based UIs to conversational interfaces to ambient, autonomous user experiences.",
         [{"title": "Tri-Modal UX Design", "desc": "Role-based Fiori launchpad designed for the tri-modal intelligence journey — interfaces that evolve from manual to conversational to ambient."},
          {"title": "Custom Fiori Apps", "desc": "SAPUI5 development with Symphony-managed CI/CD pipelines and deKorvai-validated test data for quality-assured deployments."},
          {"title": "Embedded Analytics", "desc": "deKorvai-validated real-time KPI tiles and operational dashboards — analytics you can trust because the underlying data quality is governed."},
          {"title": "Symphony-Optimized Performance", "desc": "Fiori gateway optimization with Symphony-managed caching, CDN configuration, and autonomous performance monitoring."}],
         "sap fiori implementation, enterprise ux for sap, agentic system integrator"),
        ("SAP Change Management", "OCM methodology aligned with BCS's tri-modal intelligence adoption model — preparing enterprises for the journey from rule-based operations to ambient autonomous systems.",
         [{"title": "Stakeholder Analysis", "desc": "Impact assessment mapping stakeholders to BCS's tri-modal maturity stages — identifying readiness for conversational and ambient operations."},
          {"title": "ASI Communication Strategy", "desc": "Phased communication plans explaining the Agentic System Integrator value proposition and near-zero touch operational benefits."},
          {"title": "Tri-Modal Training Programs", "desc": "Role-based training designed for three intelligence tiers — rule-based today, conversational agentic adoption, ambient autonomous readiness."},
          {"title": "Adoption Measurement", "desc": "KPIs tracking progression through tri-modal intelligence maturity — measuring the journey toward near-zero touch operations."}],
         "sap change management services, erp adoption consulting, tri-modal intelligence"),
        ("SAP Functional Customization", "Modular functional enhancements with Symphony-orchestrated configuration management and deKorvai-validated customizations across FI/CO, MM, SD, PP, and HR.",
         [{"title": "Finance (FI/CO)", "desc": "GL, AP/AR, controlling, and profitability analysis with Symphony-orchestrated period-end automation and deKorvai-validated financial data."},
          {"title": "Supply Chain (MM/SD/PP)", "desc": "Procurement, sales, and production with Symphony-managed batch operations and deKorvai-validated master data across the supply chain."},
          {"title": "Human Capital (HR)", "desc": "Personnel administration and payroll with Anugal-governed access lifecycle and Symphony-orchestrated HR batch processing."},
          {"title": "Industry Extensions", "desc": "Vertical solutions for manufacturing, retail, BFSI, and life sciences — with Symphony orchestration patterns specific to each industry."}],
         "sap functional consulting, enterprise process customization, agentic system integrator"),
        ("SAP Technical Configuration", "Symphony-integrated BTP extensions, performance tuning, and autonomous landscape governance — near-zero touch technical operations powered by the orchestration control plane.",
         [{"title": "Symphony-Managed Basis", "desc": "System installation, kernel upgrades, and transport management — with Symphony automating routine operations for near-zero touch landscape governance."},
          {"title": "Orchestrated Performance Tuning", "desc": "HANA memory management and SQL optimization with Symphony-managed batch job scheduling for autonomous peak efficiency."},
          {"title": "BTP Extensions + Symphony", "desc": "Cloud-native extensions using CAP, RAP, and ABAP Cloud — with Symphony orchestrating deployment and lifecycle management across BTP."},
          {"title": "Anugal Security Hardening", "desc": "Anugal-governed authorization concepts, SSO configuration, and vulnerability management with Symphony-automated security monitoring."}],
         "sap technical configuration, system performance optimization, agentic system integrator"),
        ("SAP Test Automation", "Symphony-orchestrated regression and UAT automation — autonomous test execution, quality dashboards, and early defect containment achieving near-zero touch quality assurance.",
         [{"title": "Symphony Test Framework", "desc": "Symphony-orchestrated test automation covering unit, integration, regression, and UAT — autonomous execution triggered by transport events."},
          {"title": "Autonomous Regression Suites", "desc": "Symphony-managed regression packs triggered automatically on every transport or upgrade — continuous validation with near-zero touch execution."},
          {"title": "Orchestrated UAT", "desc": "Symphony-orchestrated UAT cycles with automated scenario execution, deKorvai-validated test data, and autonomous sign-off workflows."},
          {"title": "Quality Dashboards", "desc": "Real-time test coverage, pass rates, and defect density analytics — Symphony monitors quality KPIs and triggers autonomous remediation workflows."}],
         "sap test automation framework, erp qa services, agentic system integrator"),
        ("SAP Functional Process Automation", "Symphony-driven autonomous automation of SAP processes across FI/CO, MM, SD, and PP — achieving near-zero touch operations across 400+ use cases with full auditability.",
         [{"title": "Autonomous Finance Operations", "desc": "Symphony-orchestrated payment runs, dunning, bank reconciliation, and period-end close — near-zero touch financial operations."},
          {"title": "Autonomous Procurement", "desc": "Symphony-managed PO creation, GR posting, invoice verification, and vendor workflows — from rule-based automation to ambient operations."},
          {"title": "Autonomous Sales Operations", "desc": "Symphony-orchestrated order processing, delivery scheduling, billing, and credit management — autonomous revenue operations."},
          {"title": "Autonomous Production", "desc": "Symphony-managed planned order conversion, material staging, and shop floor confirmation — near-zero touch manufacturing operations."}],
         "sap process automation, functional automation in erp, symphony automation framework, agentic system integrator"),
        ("SAP Managed Services", "Symphony-powered 24x7 managed operations with autonomous monitoring, self-healing workflows, and orchestration-first SLA governance — near-zero touch SAP operations at scale.",
         [{"title": "Agentic Application Support", "desc": "L1-L3 support with Symphony-orchestrated incident triage — autonomous resolution for common issues, human escalation for complex scenarios only."},
          {"title": "Autonomous Infrastructure", "desc": "Symphony-managed proactive monitoring, capacity planning, and performance optimization — self-healing infrastructure operations."},
          {"title": "Symphony Upgrade & Patching", "desc": "Autonomous security patches, support packs, and version upgrades with Symphony-orchestrated testing and rollback procedures."},
          {"title": "Continuous Autonomous Improvement", "desc": "Symphony-driven optimization reviews, process enhancements, and autonomous identification of new automation opportunities across 400+ use cases."}],
         "sap managed services, cloud erp managed support, agentic system integrator"),
        ("BTP Custom App Development", "Design and build custom applications on SAP Business Technology Platform to extend your SAP landscape with side-by-side extensions, Fiori apps, and cloud-native microservices using the CAP and RAP programming models.",
         [{"title": "Side-by-Side Extensions", "desc": "Build decoupled applications on BTP that extend S/4HANA functionality without modifying the core, ensuring clean upgrade paths and maintainability."},
          {"title": "SAP Fiori Custom Apps", "desc": "Develop role-based, responsive Fiori applications with SAP UI5 that deliver a consistent user experience across devices and integrate seamlessly with backend SAP systems."},
          {"title": "CAP & RAP Development", "desc": "Leverage the Cloud Application Programming model for BTP-based services and the RESTful ABAP Programming model for in-stack extensions to accelerate development with built-in best practices."},
          {"title": "Cloud-Native Microservices", "desc": "Architect event-driven microservices on BTP using SAP Event Mesh, API Management, and the Kyma runtime to build scalable, loosely coupled solutions that integrate with SAP and third-party systems."}],
         "sap btp development, fiori custom apps, cap model, rap development, sap cloud platform"),
        ("SAP Joule Enabling", "Activate and configure SAP's generative AI copilot Joule across your SAP landscape to deliver intelligent assistance in S/4HANA, BTP, SuccessFactors, and other SAP solutions — transforming how users interact with enterprise data and processes.",
         [{"title": "Use Case Identification & Prioritization", "desc": "Assess your business processes to identify high-value scenarios where Joule delivers measurable productivity gains — from financial posting assistance to HR self-service and procurement workflows."},
          {"title": "Technical Configuration & Activation", "desc": "Configure Joule across your SAP environment including AI Core provisioning, service entitlements, role assignments, and data access controls to ensure a secure and compliant rollout."},
          {"title": "Cross-Solution Integration", "desc": "Enable Joule's embedded capabilities across S/4HANA Cloud, SuccessFactors, Ariba, and BTP applications so users get contextual AI assistance natively within each solution."},
          {"title": "User Adoption & Change Management", "desc": "Drive meaningful adoption through targeted training, prompt engineering guidance, and feedback loops that help users move from basic queries to advanced natural-language interactions with enterprise data."}],
         "sap joule, sap ai copilot, joule enabling, sap generative ai, joule configuration"),
        ("Assessment Services", "Reduce risk and accelerate decision-making with structured assessments that evaluate your readiness for SAP RISE, analyze data volumes ahead of S/4HANA migration, and define scope and roadmaps for new SAP implementations.",
         [{"title": "RISE Readiness Assessment", "desc": "Evaluate your current SAP landscape, licensing, infrastructure, and business processes against SAP RISE with S/4HANA Cloud requirements to produce a clear readiness scorecard and transition roadmap."},
          {"title": "Data Volume Assessment", "desc": "Analyze your existing ECC or S/4HANA data volumes, growth patterns, and archiving opportunities to right-size your migration scope, reduce conversion timelines, and optimize storage costs."},
          {"title": "Discovery for Implementations", "desc": "Conduct structured discovery workshops that capture business requirements, map current-state processes, identify gaps, and deliver a defined scope, effort estimate, and implementation roadmap for new SAP deployments."},
          {"title": "Executive Reporting & Roadmaps", "desc": "Deliver clear, stakeholder-ready deliverables for each assessment including findings reports, risk registers, cost-benefit analyses, and phased roadmaps that support informed investment decisions."}],
         "sap rise assessment, data volume assessment, s4hana readiness, sap discovery workshop, implementation assessment"),
        ("SAP PO to CPI Migration", "Migrate your integration landscape from SAP Process Orchestration to SAP Integration Suite and Cloud Platform Integration with a structured approach that minimizes disruption and preserves your existing interface logic and mappings.",
         [{"title": "Interface Inventory & Analysis", "desc": "Catalog all existing PO/PI interfaces, sender-receiver channels, mappings, and adapters to establish a complete migration scope with complexity classification and prioritization."},
          {"title": "Automated Migration Tooling", "desc": "Leverage SAP's Migration Assessment and Migration Tooling within Integration Suite to auto-convert compatible ICOs to integration flows, significantly reducing manual rebuild effort."},
          {"title": "Custom Mapping & Adapter Remediation", "desc": "Address interfaces that cannot be auto-migrated by redesigning custom function mappings, Java/XSLT transformations, and adapter configurations to align with CPI's cloud-native integration patterns."},
          {"title": "Parallel Run & Cutover", "desc": "Execute parallel run testing across migrated interfaces to validate message processing, payload integrity, and error handling before orchestrating a phased cutover from PO to CPI with rollback safeguards."}],
         "sap po migration, cpi migration, sap process orchestration, sap integration suite, po to cpi"),
    ]

    for item in sap_svc_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "SAP Services", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Services", "../../index.html#services"), ("SAP Services", "index.html"), (item[0], None)], content, canonical_path=f"solutions/sap-services/{slug}.html")
        write_page(f"{ROOT}/solutions/sap-services/{slug}.html", html)


    # Salesforce Services
    sf_svc = [
        {"title": "Salesforce Consulting", "href": "salesforce-consulting.html", "desc": "ASI-powered CRM visioning with Symphony orchestration planning, deKorvai data quality assessment, and tri-modal intelligence roadmaps."},
        {"title": "Salesforce Development", "href": "salesforce-development.html", "desc": "Custom Lightning components with Symphony-orchestrated CI/CD, deKorvai-validated test data, and Anugal-governed access patterns."},
        {"title": "Salesforce Implementation", "href": "salesforce-implementation.html", "desc": "End-to-end deployment with Symphony-orchestrated go-live, deKorvai-validated data migration, and near-zero touch post-launch operations."},
        {"title": "Salesforce Integration", "href": "salesforce-integration.html", "desc": "Symphony-orchestrated integration with SAP, OpenText, and enterprise systems — autonomous, self-healing cross-platform connectivity."},
        {"title": "Salesforce Data Cloud Services", "href": "salesforce-data-cloud-services.html", "desc": "Customer 360 powered by deKorvai's data quality, scrambling, and ETL — the data foundation for agentic CX operations."},
        {"title": "Salesforce Managed Services", "href": "salesforce-managed-services.html", "desc": "Symphony-powered post-implementation operations with autonomous monitoring, release management, and near-zero touch CRM governance."},
        {"title": "Adoption & Change Enablement", "href": "adoption-and-change-enablement.html", "desc": "Tri-modal intelligence adoption programs — guiding users from rule-based CRM to conversational agentic to ambient autonomous operations."},
        {"title": "Salesforce Reseller Licensing", "href": "salesforce-reseller-licensing.html", "desc": "Authorized license reselling with Symphony-managed usage analytics, autonomous renewal tracking, and cost optimization."},
        {"title": "Agentforce Services", "href": "agentforce-services.html", "desc": "Agentic AI enablement — the conversational layer of BCS's tri-modal intelligence model with Symphony cross-platform orchestration."},
    ]

    content = l1_landing("Salesforce Services", "Services", "CRM services from the Agentic System Integrator. Symphony-orchestrated delivery, deKorvai-validated CRM data, and tri-modal intelligence — transforming Salesforce from a CRM tool to an autonomous customer operations platform.", "BCS delivers comprehensive Salesforce services — but as the Agentic System Integrator, we embed Symphony orchestration, deKorvai data quality, and Anugal identity governance into every engagement. The result: CRM implementations that don't just go live — they operate autonomously, scale through orchestration density, and evolve through tri-modal intelligence from rule-based to ambient operations.", sf_svc, related_platforms=["Symphony", "deKorvai", "MuleSoft"])
    html = page_template("Salesforce Services", "Salesforce consulting, development, implementation, and managed services by BCS", "salesforce consulting partner, crm modernization, customer 360 enablement", [("Services", "../../index.html#services"), ("Salesforce Services", None)], content, canonical_path="solutions/salesforce-services/index.html")
    write_page(f"{ROOT}/solutions/salesforce-services/index.html", html)

    sf_svc_details = [
        ("Salesforce Consulting", "ASI-powered CRM advisory — visioning with Symphony orchestration planning, deKorvai data quality assessment, and tri-modal intelligence roadmaps that plan for autonomous CX operations.",
         [{"title": "CRM Health Check", "desc": "Comprehensive assessment identifying optimization opportunities plus Symphony orchestration and deKorvai data quality readiness gaps."},
          {"title": "ASI Process Alignment", "desc": "Map business processes to Salesforce capabilities with Symphony orchestration opportunities — identifying where near-zero touch operations are achievable."},
          {"title": "Tri-Modal Roadmap", "desc": "Phased roadmap with orchestration milestones — rule-based quick wins, conversational agentic initiatives, and ambient autonomous targets."},
          {"title": "Adoption Readiness", "desc": "Change readiness assessment aligned with tri-modal intelligence maturity — preparing teams for the shift from manual CRM to autonomous operations."}],
         "crm consulting services, salesforce advisory partner, agentic system integrator"),
        ("Salesforce Development", "Custom Lightning components with Symphony-orchestrated CI/CD, deKorvai-validated test data, and Anugal-governed access — development that enables autonomous operations, not just features.",
         [{"title": "Lightning Development", "desc": "Custom LWC components and Aura applications with Symphony-orchestrated deployment pipelines and deKorvai-validated test data."},
          {"title": "Symphony-Managed Apex Automation", "desc": "Triggers and batch jobs orchestrated by Symphony — enabling cross-system automation that extends beyond Salesforce into SAP and OpenText."},
          {"title": "Integration Development", "desc": "API development with Symphony-managed lifecycle — autonomous monitoring, error recovery, and scaling across all integration points."},
          {"title": "Anugal Code Governance", "desc": "Code review standards with Anugal-governed deployment access, Symphony-managed CI/CD pipelines, and deKorvai-validated test quality."}],
         "salesforce app development, crm customization services, agentic system integrator"),
        ("Salesforce Implementation", "End-to-end deployment with Symphony-orchestrated go-live, deKorvai-validated data migration, and near-zero touch post-launch operations — the ASI implementation difference.",
         [{"title": "Discovery & Design", "desc": "Requirements gathering with ASI architecture planning — designing for Symphony orchestration and near-zero touch operations from the start."},
          {"title": "Configuration & Build", "desc": "Standard and custom configuration with Symphony-orchestrated testing and deKorvai-validated data quality throughout."},
          {"title": "deKorvai Data Migration", "desc": "Data mapping, cleansing, and transformation powered by deKorvai — quality, scrambling, and ETL in one platform with validated loading."},
          {"title": "Autonomous Go-Live", "desc": "Tri-modal training, Symphony-orchestrated go-live support, and near-zero touch hypercare transitioning to autonomous operations."}],
         "salesforce implementation partner, crm rollout services, agentic system integrator"),
        ("Salesforce Integration", "Symphony-orchestrated integration between Salesforce, SAP, OpenText, and enterprise systems — autonomous, self-healing connectivity with deKorvai-validated data quality across all touchpoints.",
         [{"title": "Symphony + MuleSoft Integration", "desc": "API-led integration with Symphony orchestrating MuleSoft operations — autonomous monitoring, scaling, and error recovery across Anypoint Platform."},
          {"title": "Autonomous Connectors", "desc": "Salesforce Connect and Change Data Capture with Symphony-managed real-time sync — self-healing data replication across enterprise systems."},
          {"title": "deKorvai Data Governance", "desc": "deKorvai-powered master data management, duplicate detection, and cross-system data quality — not just connectivity, but data integrity."},
          {"title": "Anugal Security & Compliance", "desc": "Anugal-governed OAuth and SAML integration with Symphony-managed security monitoring across all cross-system data exchange."}],
         "salesforce integration services, hybrid crm integration, agentic system integrator"),
        ("Salesforce Data Cloud Services", "Customer 360 powered by deKorvai's three capabilities — data quality, data scrambling, and ETL — the data foundation for autonomous, agentic CX operations.",
         [{"title": "deKorvai Data Ingestion", "desc": "Connect first-party, second-party, and third-party sources with deKorvai ETL — governed, quality-validated ingestion into Data Cloud."},
          {"title": "Identity Resolution + Anugal", "desc": "AI-powered identity matching enhanced by Anugal governance — resolving identities with privacy compliance and access-governed profile management."},
          {"title": "Symphony-Orchestrated Activation", "desc": "Build audiences and activate across touchpoints — Symphony orchestrates cross-cloud activation workflows for near-zero touch personalization."},
          {"title": "deKorvai Governance Framework", "desc": "deKorvai-powered data privacy controls, consent management, and regulatory compliance (GDPR, CCPA) with continuous quality monitoring."}],
         "data cloud implementation, customer data platform consulting, dekorvai data quality"),
        ("Salesforce Managed Services", "Symphony-powered post-implementation operations with autonomous monitoring, release management, and near-zero touch CRM governance — managed services for the agentic era.",
         [{"title": "Agentic Application Support", "desc": "Tiered support with Symphony-orchestrated incident triage — autonomous resolution for routine issues, human escalation only when needed."},
          {"title": "Autonomous Release Management", "desc": "Symphony-managed Salesforce release cycles with automated impact assessment, deKorvai-validated testing, and autonomous deployment."},
          {"title": "Symphony Performance Optimization", "desc": "Autonomous health checks, governor limit monitoring, and Symphony-orchestrated performance tuning — near-zero touch CRM operations."},
          {"title": "Continuous Innovation Sprints", "desc": "Monthly sprints delivering features with Symphony-identified automation opportunities — orchestration density that continuously improves operations."}],
         "salesforce managed services, crm support outsourcing, agentic system integrator"),
        ("Adoption & Change Enablement", "Tri-modal intelligence adoption programs — guiding users and organizations from rule-based CRM operations to conversational agentic to ambient autonomous customer operations.",
         [{"title": "Tri-Modal Communication Plans", "desc": "Multi-channel strategy explaining the ASI value proposition — preparing users for the evolution from manual to conversational to ambient operations."},
          {"title": "Intelligence-Tier Training", "desc": "Role-specific training across three intelligence tiers — rule-based fundamentals, conversational agentic adoption, ambient autonomous readiness."},
          {"title": "ASI Leadership Coaching", "desc": "Executive enablement on the Agentic System Integrator model — articulating the business value of near-zero touch operations and orchestration density."},
          {"title": "Tri-Modal Success Tracking", "desc": "Adoption dashboards measuring progression through tri-modal intelligence maturity — from login rates to orchestration utilization to autonomous operation metrics."}],
         "salesforce adoption services, crm change enablement, tri-modal intelligence, agentic system integrator"),
        ("Salesforce Reseller Licensing", "Authorized license reselling with Symphony-managed usage analytics, autonomous renewal tracking, and orchestration-driven cost optimization.",
         [{"title": "Edition Advisory", "desc": "Compare editions against actual needs — Symphony usage analytics reveal true utilization patterns traditional assessments miss."},
          {"title": "Symphony License Optimization", "desc": "Right-size your portfolio with Symphony-analyzed usage data — autonomous recommendations based on actual consumption, not estimates."},
          {"title": "Autonomous Renewal Management", "desc": "Symphony-managed proactive renewal planning with automated cost optimization recommendations and negotiation data preparation."},
          {"title": "Compliance Tracking", "desc": "Symphony-managed license usage monitoring — autonomous compliance validation ensuring Salesforce terms and entitlements are always met."}],
         "salesforce license management, crm license reseller, agentic system integrator"),
        ("Agentforce Services", "Agentic AI enablement — the conversational layer of BCS's tri-modal intelligence model. Symphony-orchestrated cross-platform agents that operate across Salesforce, SAP, and enterprise systems.",
         [{"title": "Tri-Modal Agent Configuration", "desc": "Set up AI agents aligned with BCS's tri-modal maturity model — rule-based triage, conversational agentic resolution, ambient autonomous operations."},
          {"title": "Symphony-Enhanced Training", "desc": "Train agents with Symphony-aggregated cross-system data — not just Salesforce data, but SAP, OpenText, and enterprise context for truly intelligent agents."},
          {"title": "Cross-Platform Workflow Integration", "desc": "Symphony enables Agentforce to trigger workflows across Salesforce, SAP, and any enterprise system — true agentic operations, not single-cloud chatbots."},
          {"title": "Autonomous Performance Monitoring", "desc": "Symphony-orchestrated agent analytics tracking resolution rates, escalation patterns, and tri-modal maturity progression toward ambient operations."}],
         "ai agent implementation, conversational crm automation, tri-modal intelligence, agentic system integrator"),
    ]

    for item in sf_svc_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Salesforce Services", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Services", "../../index.html#services"), ("Salesforce Services", "index.html"), (item[0], None)], content, canonical_path=f"solutions/salesforce-services/{slug}.html")
        write_page(f"{ROOT}/solutions/salesforce-services/{slug}.html", html)


    # OpenText Services
    ot_svc = [
        {"title": "OpenText Consulting & Advisory", "href": "opentext-consulting-and-advisory.html", "desc": "ASI-powered ECM strategy with Symphony orchestration planning, deKorvai data quality assessment, and Anugal governance roadmaps."},
        {"title": "OpenText Implementation & Migration", "href": "opentext-implementation-and-migration.html", "desc": "Symphony-orchestrated implementation for ECM, Documentum, xECM, Capture, and Exstream with deKorvai-validated content migration."},
        {"title": "OpenText Integration & Automation", "href": "opentext-integration-and-automation.html", "desc": "Symphony-orchestrated integration connecting OpenText with SAP, Salesforce, and enterprise systems for autonomous content operations."},
        {"title": "OpenText Managed Services", "href": "opentext-managed-services-and-support.html", "desc": "Symphony-powered 24x7 managed operations with autonomous monitoring, self-healing content workflows, and near-zero touch governance."},
        {"title": "OpenText Training & Hypercare", "href": "opentext-training-and-hypercare.html", "desc": "Tri-modal intelligence adoption programs and post-go-live support — preparing teams for autonomous content operations."},
    ]

    content = l1_landing("OpenText Services", "Services", "OpenText services from the Agentic System Integrator. Symphony-orchestrated content operations, deKorvai-validated archives, and Anugal-governed access — transforming ECM from passive storage to autonomous content intelligence.", "BCS delivers comprehensive OpenText services — but as the Agentic System Integrator, we embed Symphony orchestration, deKorvai data quality, and Anugal identity governance into every engagement. The result: content operations that run autonomously, scale through orchestration density, and evolve from rule-based workflows to ambient content intelligence.", ot_svc, related_platforms=["Symphony", "deKorvai", "Anugal"])
    html = page_template("OpenText Services", "OpenText consulting, implementation, integration, and managed services by BCS", "opentext consulting partner, enterprise content services provider", [("Services", "../../index.html#services"), ("OpenText Services", None)], content, canonical_path="solutions/opentext-services/index.html")
    write_page(f"{ROOT}/solutions/opentext-services/index.html", html)

    ot_svc_details = [
        ("OpenText Consulting & Advisory", "ASI-powered ECM strategy with Symphony orchestration planning, deKorvai content quality assessment, and Anugal governance roadmaps — planning for autonomous content operations, not just document management.",
         [{"title": "ASI ECM Strategy", "desc": "Define your enterprise content vision with Symphony orchestration opportunities — identifying content processes ready for near-zero touch operations."},
          {"title": "Legacy Assessment", "desc": "Evaluate existing content infrastructure with deKorvai data quality analysis — identifying migration paths and content integrity requirements."},
          {"title": "Orchestration-First Blueprint", "desc": "Technical architecture embedding Symphony orchestration, deKorvai quality validation, and Anugal governance from the design phase."},
          {"title": "ASI Business Case", "desc": "ROI modeling with ASI-specific value projections — quantifying autonomous content operations and orchestration density vs. traditional ECM consulting."}],
         "opentext advisory services, ecm strategy consulting, agentic system integrator"),
        ("OpenText Implementation & Migration", "Symphony-orchestrated implementation with deKorvai-validated content migration and Anugal-governed access — zero-downtime migrations achieving autonomous content operations from day one.",
         [{"title": "Symphony-Orchestrated Implementation", "desc": "Agile delivery with Symphony managing cutover sequences, deKorvai validating content integrity, and Anugal governing access from go-live."},
          {"title": "deKorvai Content Migration", "desc": "Content migration with deKorvai-validated metadata preservation, quality checks, and automated reconciliation across legacy and target systems."},
          {"title": "Symphony Zero-Downtime Migration", "desc": "Symphony-orchestrated parallel running and phased cutover — autonomous migration management ensuring business continuity."},
          {"title": "Autonomous Quality Assurance", "desc": "Symphony-managed comprehensive testing with deKorvai-validated test data — autonomous functional, integration, and performance testing."}],
         "opentext implementation services, ecm migration consulting, agentic system integrator"),
        ("OpenText Integration & Automation", "Symphony-orchestrated integration connecting OpenText with SAP, Salesforce, and enterprise systems — autonomous content operations across the entire enterprise landscape.",
         [{"title": "Symphony SAP Integration", "desc": "Symphony-orchestrated deep integration with SAP business objects — autonomous content lifecycle management with contextual governance."},
          {"title": "Cross-Platform Content Operations", "desc": "Embedded content management within Salesforce — Symphony coordinates cross-system content workflows between OpenText, SAP, and CRM."},
          {"title": "Symphony API Orchestration", "desc": "RESTful API design managed by Symphony's orchestration control plane — autonomous monitoring, scaling, and self-healing integration."},
          {"title": "Autonomous Process Orchestration", "desc": "Symphony extends AppWorks and BTP workflow automation — enabling cross-system content orchestration with near-zero touch operations."}],
         "opentext integration services, content workflow automation, agentic system integrator"),
        ("OpenText Managed Services & Support", "Symphony-powered 24x7 managed operations with autonomous monitoring, self-healing content workflows, and near-zero touch ECM governance at scale.",
         [{"title": "Autonomous 24x7 Monitoring", "desc": "Symphony-managed continuous monitoring with autonomous anomaly detection, alerting, and self-healing incident response."},
          {"title": "Symphony Patch Management", "desc": "Symphony-orchestrated security patches and version updates — autonomous deployment with deKorvai-validated testing and automated rollback."},
          {"title": "Autonomous Performance Optimization", "desc": "Symphony-driven proactive capacity planning, query optimization, and infrastructure tuning — near-zero touch performance management."},
          {"title": "Continuous Innovation", "desc": "Monthly enhancement sprints with Symphony-identified automation opportunities — orchestration density that continuously improves content operations."}],
         "opentext managed services, ecm support outsourcing, agentic system integrator"),
        ("OpenText Training & Hypercare", "Tri-modal intelligence adoption programs and post-go-live support — preparing teams for the evolution from manual content management to autonomous content operations.",
         [{"title": "Tri-Modal End-User Training", "desc": "Role-based training across three intelligence tiers — rule-based content management, conversational agentic workflows, ambient autonomous operations."},
          {"title": "ASI Admin Training", "desc": "Technical training covering Symphony orchestration monitoring, deKorvai quality management, and Anugal access governance administration."},
          {"title": "Symphony-Managed Hypercare", "desc": "Symphony-orchestrated post-go-live support with autonomous issue detection, rapid resolution, and stabilization monitoring."},
          {"title": "Autonomous Operations Transition", "desc": "Knowledge transfer focused on Symphony orchestration self-sufficiency — transitioning teams to manage near-zero touch operations independently."}],
         "opentext training services, ecm hypercare support, agentic system integrator"),
    ]

    for item in ot_svc_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "OpenText Services", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Services", "../../index.html#services"), ("OpenText Services", "index.html"), (item[0], None)], content, canonical_path=f"solutions/opentext-services/{slug}.html")
        write_page(f"{ROOT}/solutions/opentext-services/{slug}.html", html)


    # Cloud & Infrastructure Services
    cloud_svc = [
        {"title": "Cloud Migration", "href": "cloud-migration.html", "desc": "Symphony-orchestrated cloud migration with deKorvai-validated data integrity and near-zero touch workload re-architecture across AWS, Azure, and GCP."},
        {"title": "Infrastructure Management", "href": "infrastructure-management.html", "desc": "Symphony-powered autonomous monitoring, self-healing infrastructure, and near-zero touch operations with orchestration density scaling."},
        {"title": "Cloud DevOps", "href": "cloud-devops.html", "desc": "Symphony-orchestrated CI/CD pipelines, Infrastructure-as-Code, and autonomous cross-cloud deployment with self-healing operations."},
        {"title": "Cloud Security", "href": "cloud-security.html", "desc": "Anugal-governed identity management, Symphony-orchestrated threat monitoring, and autonomous compliance with near-zero touch security operations."},
    ]

    content = l1_landing("Cloud & Infrastructure Services", "Services", "Cloud services from the Agentic System Integrator. Symphony-orchestrated infrastructure, Anugal-governed security, and near-zero touch operations — cloud transformation that runs itself.", "BCS delivers cloud transformation services powered by the Agentic System Integrator approach. Symphony orchestrates infrastructure operations across AWS, Azure, and GCP with autonomous monitoring and self-healing capabilities. Anugal governs cloud identity and access. The result: near-zero touch cloud operations with orchestration density that scales without scaling headcount.", cloud_svc, related_platforms=["Symphony", "Anugal"])
    html = page_template("Cloud & Infrastructure Services", "Cloud migration, infrastructure management, DevOps, and security services by BCS", "cloud transformation partner, hybrid infrastructure services", [("Services", "../../index.html#services"), ("Cloud & Infrastructure", None)], content, canonical_path="solutions/cloud-infrastructure/index.html")
    write_page(f"{ROOT}/solutions/cloud-infrastructure/index.html", html)

    cloud_details = [
        ("Cloud Migration", "Symphony-orchestrated cloud migration with deKorvai-validated data integrity — lift-and-shift, re-platforming, and containerization with near-zero touch cutover execution.",
         [{"title": "ASI Readiness Assessment", "desc": "Evaluate workloads with Symphony-informed automation opportunity mapping — identifying which cloud operations can achieve near-zero touch from day one."},
          {"title": "Symphony-Orchestrated Migration", "desc": "Proven frameworks with Symphony-managed cutover sequences — autonomous lift-and-shift, re-platforming, and refactoring with minimal downtime."},
          {"title": "Containerization", "desc": "Modernize applications with Docker and Kubernetes — Symphony orchestrates container lifecycle management for autonomous, self-healing deployments."},
          {"title": "Autonomous Data Center Exit", "desc": "Symphony-orchestrated data center decommissioning with deKorvai-validated data integrity and autonomous post-migration operations."}],
         "cloud migration services, data center modernization, agentic system integrator"),
        ("Infrastructure Management", "Symphony-powered autonomous infrastructure operations with self-healing monitoring, near-zero touch patching, and orchestration density that scales without headcount.",
         [{"title": "Autonomous 24x7 Monitoring", "desc": "Symphony-powered continuous monitoring with autonomous anomaly detection, self-healing response, and tri-modal intelligence escalation."},
          {"title": "Symphony Patch Management", "desc": "Symphony-orchestrated autonomous patching cycles for OS, middleware, and database layers with deKorvai-validated compliance tracking."},
          {"title": "Predictive Capacity Planning", "desc": "Symphony-driven predictive capacity analytics with autonomous resource allocation and cost optimization — near-zero touch scaling."},
          {"title": "Symphony Automation Frameworks", "desc": "Symphony's orchestration control plane managing routine tasks, auto-scaling, and self-healing across 400+ infrastructure automation use cases."}],
         "it infrastructure management, managed infrastructure services, agentic system integrator"),
        ("Cloud DevOps", "Symphony-orchestrated CI/CD pipelines, Infrastructure-as-Code, and autonomous deployment — self-healing cloud operations with near-zero touch release governance.",
         [{"title": "Symphony CI/CD Pipelines", "desc": "Symphony-orchestrated automated build, test, and deployment with deKorvai-validated test data and autonomous quality gates."},
          {"title": "Orchestrated Infrastructure-as-Code", "desc": "Terraform, Ansible, and CloudFormation managed by Symphony — autonomous provisioning, version control, and drift detection."},
          {"title": "Autonomous Observability", "desc": "Symphony-integrated unified logging, metrics, and tracing — autonomous anomaly detection and self-healing across the full stack."},
          {"title": "Autonomous Release Governance", "desc": "Symphony-managed release cycles with Anugal-governed approvals, autonomous rollback, and complete change audit trails."}],
         "cloud devops consulting, ci cd automation services, agentic system integrator"),
        ("Cloud Security", "Anugal-governed identity management, Symphony-orchestrated threat monitoring, and autonomous compliance — near-zero touch cloud security operations.",
         [{"title": "Anugal Identity & Access", "desc": "Anugal-governed cloud IAM design, SSO integration, and privileged access management across multi-cloud — governing the 70% of applications traditional IAM tools miss."},
          {"title": "Symphony Threat Monitoring", "desc": "Symphony-orchestrated real-time security event monitoring with autonomous threat detection and self-healing incident response."},
          {"title": "Autonomous Compliance", "desc": "Symphony-managed continuous compliance validation against SOC 2, ISO 27001, HIPAA — autonomous remediation and audit-ready reporting."},
          {"title": "Orchestrated Cost Optimization", "desc": "Symphony-driven cloud cost analytics with autonomous reserved instance management and right-sizing — near-zero touch cost governance."}],
         "cloud security services, cloud optimization, anugal identity governance, agentic system integrator"),
    ]

    for item in cloud_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Cloud & Infrastructure", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Services", "../../index.html#services"), ("Cloud & Infrastructure", "index.html"), (item[0], None)], content, canonical_path=f"solutions/cloud-infrastructure/{slug}.html")
        write_page(f"{ROOT}/solutions/cloud-infrastructure/{slug}.html", html)


    # =====================================================
    # DATA PRACTICE SERVICES
    # =====================================================

    data_practice_svc = [
        {"title": "Data Strategy & Assessment", "href": "data-strategy-and-assessment.html", "desc": "Comprehensive data landscape analysis across Azure, AWS, GCP, and SAP — identifying automation opportunities, data maturity gaps, and a Symphony-informed roadmap to modern data operations."},
        {"title": "Data Platform Setup", "href": "data-platform-setup.html", "desc": "End-to-end data platform provisioning on Azure Synapse, AWS Redshift, GCP BigQuery, SAP BW/4HANA, and SAP Datasphere — architected for scale with Symphony-orchestrated deployment."},
        {"title": "Data Platform Management", "href": "data-platform-management.html", "desc": "Symphony-powered autonomous data platform operations — monitoring, patching, performance tuning, and cost optimization across Azure, AWS, GCP, and SAP data environments."},
        {"title": "Data Migration & Integration", "href": "data-migration-and-integration.html", "desc": "deKorvai-powered data migration with built-in profiling, scrambling, and quality validation at every stage — ensuring every record arrives clean, compliant, and production-ready across all platforms."},
        {"title": "Data Governance & Quality", "href": "data-governance-and-quality.html", "desc": "deKorvai continuous profiling, automated quality scoring, production-grade scrambling, and ETL quality gates — combined with Anugal-governed access controls for complete data governance."},
        {"title": "Data Analytics & BI", "href": "data-analytics-and-bi.html", "desc": "Business intelligence and analytics solutions on SAP Analytics Cloud, Power BI, Looker, and QuickSight — self-service analytics with Symphony-orchestrated data pipelines."},
    ]

    content = l1_landing("Data Practice", "Services", "Data services from the World's First Agentic System Integrator. Setting up, managing, and optimizing data platforms across Azure, AWS, GCP, SAP BW, and Datasphere — with Symphony-orchestrated automation and deKorvai-governed data quality.", "BCS delivers comprehensive data practice services powered by the Agentic System Integrator approach. From setting up enterprise data platforms on Azure, AWS, GCP, SAP BDC, SAP BW/4HANA, and SAP Datasphere to managing them with Symphony-orchestrated autonomous operations — we help enterprises build modern data foundations. deKorvai ensures data quality, scrambling, and ETL governance. Anugal governs data access and identity. The result: data platforms that run with near-zero touch operations and orchestration density that scales.", data_practice_svc, related_platforms=["deKorvai", "Symphony", "Anugal"])
    html = page_template("Data Practice — Data Platform Services", "Data platform setup and management services on Azure, AWS, GCP, SAP BW, and Datasphere by BCS — the World's First Agentic System Integrator.", "data platform services, data practice, Azure data, AWS data, GCP BigQuery, SAP BW, SAP Datasphere, SAP BDC, data migration, data governance, data analytics", [("Services", "../../index.html#services"), ("Data Practice", None)], content, canonical_path="solutions/data-practice/index.html")
    write_page(f"{ROOT}/solutions/data-practice/index.html", html)

    data_practice_details = [
        ("Data Strategy & Assessment", "Comprehensive data landscape assessment across Azure, AWS, GCP, and SAP ecosystems — identifying automation opportunities, platform consolidation paths, and a Symphony-informed roadmap to modern, autonomous data operations.",
         [{"title": "Data Maturity Assessment", "desc": "Evaluate your current data landscape across cloud and on-premise platforms — assessing data quality, governance gaps, integration complexity, and automation readiness with Symphony-informed scoring."},
          {"title": "Platform Rationalization", "desc": "Analyze your data platform sprawl across Azure, AWS, GCP, SAP BW, and Datasphere — identifying consolidation opportunities, cost optimization paths, and the right multi-cloud data architecture."},
          {"title": "Data Automation Roadmap", "desc": "Symphony-informed roadmap identifying which data operations can achieve near-zero touch — from ETL pipelines to data quality monitoring to access governance with Anugal."},
          {"title": "Business Case Development", "desc": "Quantified ROI analysis for data platform modernization — comparing current operational costs against Symphony-orchestrated autonomous data operations with deKorvai quality assurance."}],
         "data strategy consulting, data assessment, data maturity, data platform rationalization, agentic system integrator"),
        ("Data Platform Setup", "End-to-end data platform provisioning on Azure Synapse, AWS Redshift, GCP BigQuery, SAP BW/4HANA, SAP BDC, and SAP Datasphere — architected for scale with Symphony-orchestrated deployment and deKorvai-governed data quality from day one.",
         [{"title": "Azure Data Platform", "desc": "Set up Azure Data Factory, Synapse Analytics, Azure Databricks, and Azure Data Lake — Symphony-orchestrated provisioning with automated security configuration and deKorvai quality gates."},
          {"title": "AWS Data Platform", "desc": "Deploy AWS Glue, Redshift, Lake Formation, EMR, and Athena — Symphony-managed infrastructure-as-code provisioning with automated networking, IAM, and data catalog setup."},
          {"title": "GCP Data Platform", "desc": "Provision BigQuery, Dataflow, Cloud Composer, and Dataproc — Symphony-orchestrated deployment with automated data governance policies and cost controls from the start."},
          {"title": "SAP BW, BDC & Datasphere", "desc": "Set up SAP BW/4HANA, SAP Business Data Cloud, and SAP Datasphere — federated data modeling, replication services, and integration with existing SAP landscapes orchestrated by Symphony."}],
         "data platform setup, Azure Synapse, AWS Redshift, GCP BigQuery, SAP BW, SAP Datasphere, SAP BDC, data lake, agentic system integrator"),
        ("Data Platform Management", "Symphony-powered autonomous data platform operations across Azure, AWS, GCP, and SAP — monitoring, patching, performance tuning, and cost optimization with near-zero touch orchestration density.",
         [{"title": "Autonomous Platform Monitoring", "desc": "Symphony-orchestrated 24x7 monitoring across all data platforms — autonomous anomaly detection, self-healing incident response, and tri-modal intelligence escalation for complex issues."},
          {"title": "Performance Tuning & Optimization", "desc": "Symphony-driven continuous performance optimization — query tuning, partition management, caching strategies, and resource allocation across Azure, AWS, GCP, and SAP data platforms."},
          {"title": "Patch & Upgrade Management", "desc": "Symphony-orchestrated autonomous patching and version upgrades for data platforms — zero-downtime deployments with deKorvai-validated data integrity checks before and after every change."},
          {"title": "Cost Governance", "desc": "Symphony-managed cloud data platform cost optimization — autonomous reserved capacity management, right-sizing recommendations, and spending alerts across multi-cloud data environments."}],
         "data platform management, managed data services, data platform operations, cloud data management, agentic system integrator"),
        ("Data Migration & Integration", "deKorvai-powered data migration with built-in profiling, scrambling, and quality validation at every stage. Symphony orchestrates the pipeline, deKorvai ensures every record arrives clean, compliant, and production-ready — across Azure, AWS, GCP, and SAP platforms.",
         [{"title": "deKorvai Migration Profiling & Validation", "desc": "deKorvai profiles source data before migration — detecting anomalies, missing values, referential integrity issues, and format inconsistencies. Post-migration, deKorvai runs automated reconciliation to guarantee zero data loss and complete accuracy across every table and field."},
          {"title": "deKorvai Data Scrambling for Non-Production", "desc": "deKorvai scrambles sensitive data (PII, financial, healthcare) for development, testing, and QA environments during migration — maintaining referential integrity and realistic data distributions while ensuring GDPR, HIPAA, and SOX compliance. No production data ever reaches non-production systems unprotected."},
          {"title": "SAP Data Migration with deKorvai", "desc": "Specialized SAP BW to BW/4HANA, SAP BDC, and SAP Datasphere migrations — deKorvai validates data quality at extraction, transformation, and load stages. Symphony manages cutover sequences while deKorvai ensures master data, transactional data, and hierarchies migrate with full integrity."},
          {"title": "Cloud Data Migration & ETL Orchestration", "desc": "Symphony-orchestrated data migration and ETL/ELT pipelines across Azure Data Factory, AWS Glue, GCP Dataflow, and SAP Data Services — with deKorvai quality gates at every stage ensuring data arrives clean, deduplicated, and ready for consumption."},
          {"title": "Cross-Platform Data Integration", "desc": "Real-time and batch data integration between SAP, Salesforce, and cloud data platforms — Symphony-orchestrated data flows with deKorvai profiling at source and target, automated schema mapping, and continuous quality monitoring across all integration points."}],
         "data migration services, deKorvai, data scrambling, data profiling, ETL orchestration, data integration, SAP data migration, cloud data migration, data quality validation, agentic system integrator"),
        ("Data Governance & Quality", "deKorvai is the backbone of enterprise data governance — continuous profiling, automated quality scoring, production-grade scrambling, and compliance monitoring across every data platform. Combined with Anugal-governed access controls, your data stays clean, secure, and trustworthy.",
         [{"title": "deKorvai Continuous Data Profiling", "desc": "deKorvai continuously profiles data across all platforms — detecting schema drift, value distribution anomalies, null patterns, and referential integrity breaks in real-time. Automated quality scores give instant visibility into data health across Azure, AWS, GCP, SAP BW, and Datasphere."},
          {"title": "deKorvai Data Scrambling & Compliance", "desc": "deKorvai provides production-grade data scrambling for non-production environments — protecting PII, financial data, and healthcare records while maintaining realistic data relationships. Supports GDPR, HIPAA, SOX, and industry-specific compliance requirements with full audit trails."},
          {"title": "deKorvai ETL Quality Gates", "desc": "deKorvai embeds quality gates into every ETL/ELT pipeline — validating data at extraction, transformation, and load stages. Automated rejection rules, exception handling, and quality trend reporting ensure only clean data reaches your data warehouse, lake, or analytics layer."},
          {"title": "Anugal Data Access Governance", "desc": "Anugal-governed data access management — role-based and attribute-based access controls across all data platforms, ensuring the right people access the right data. Covers the 70% of data applications that traditional governance tools miss."},
          {"title": "Master Data & Data Catalog", "desc": "Cross-platform master data governance with deKorvai-validated golden records — deduplication, standardization, and synchronization across SAP, Salesforce, and cloud data stores. Enterprise data cataloging for discoverability and compliance."}],
         "data governance, data quality, deKorvai, data profiling, data scrambling, data catalog, master data management, Anugal, ETL quality, agentic system integrator"),
        ("Data Analytics & BI", "Business intelligence and analytics solutions on SAP Analytics Cloud, Power BI, Looker, and QuickSight — self-service analytics powered by Symphony-orchestrated data pipelines and deKorvai-governed data quality.",
         [{"title": "SAP Analytics Cloud", "desc": "SAP Analytics Cloud implementation with Symphony-orchestrated data connections to BW/4HANA, Datasphere, and S/4HANA — planning, predictive analytics, and real-time dashboards."},
          {"title": "Power BI & Azure Analytics", "desc": "Microsoft Power BI deployment with Azure Synapse and Databricks integration — Symphony-managed data refresh pipelines and deKorvai-validated data quality for trusted insights."},
          {"title": "GCP Looker & BigQuery Analytics", "desc": "Looker and BigQuery analytics deployment with Symphony-orchestrated data pipelines — semantic modeling, governed metrics, and self-service exploration at scale."},
          {"title": "Self-Service Analytics Enablement", "desc": "Governed self-service analytics frameworks with deKorvai-certified datasets, Anugal-managed access policies, and Symphony-automated data preparation pipelines for business users."}],
         "data analytics, business intelligence, SAP Analytics Cloud, Power BI, Looker, BigQuery, self-service analytics, agentic system integrator"),
    ]

    for item in data_practice_details:
        slug = slugify(item[0])
        content = detail_page(item[0], "Data Practice", item[1], item[2])
        html = page_template(item[0], truncate_description(item[1]), item[3], [("Services", "../../index.html#services"), ("Data Practice", "index.html"), (item[0], None)], content, canonical_path=f"solutions/data-practice/{slug}.html")
        write_page(f"{ROOT}/solutions/data-practice/{slug}.html", html)


    # =====================================================
    # INSIGHTS PAGES
    # =====================================================

    print("\n=== Generating Insights Pages ===\n")

    # Insights hub
    insights_items = [
        {"title": "Blogs", "href": "blogs.html", "desc": "Agentic System Integrator thought leadership — perspectives on orchestration density, tri-modal intelligence, and near-zero touch operations.", "type": "Content"},
        {"title": "Success Stories", "href": "success-stories.html", "desc": "Real outcomes powered by Symphony, deKorvai, and Anugal — how the ASI model delivers results traditional SIs cannot.", "type": "Case Studies"},
        {"title": "Events", "href": "events.html", "desc": "BCS at SAP Sapphire, Dreamforce, and industry forums — presenting the Agentic System Integrator vision.", "type": "Events"},
        {"title": "Webinars", "href": "webinars.html", "desc": "Live and on-demand sessions on Symphony orchestration, deKorvai data quality, Anugal governance, and tri-modal intelligence.", "type": "Video"},
        {"title": "Newsroom", "href": "newsroom.html", "desc": "Press coverage of BCS as the category-defining Agentic System Integrator.", "type": "Press"},
    ]

    content = l1_landing("Insights", "Insights & Resources", "Thought leadership from the Agentic System Integrator. Expert perspectives on orchestration density, tri-modal intelligence, and near-zero touch enterprise operations.", "Stay informed with the latest thinking from BCS — the Agentic System Integrator. Our experts share perspectives on Symphony orchestration, deKorvai data quality, Anugal governance, tri-modal intelligence, and the future of near-zero touch enterprise operations.", [{"title": i["title"], "href": i["href"], "desc": i["desc"]} for i in insights_items])
    html = page_template("Insights", "BCS insights, blogs, success stories, events, and webinars", "enterprise transformation insights, sap blogs, salesforce best practices", [("Insights", None)], content, depth=1, canonical_path="insights/index.html")
    write_page(f"{ROOT}/insights/index.html", html)

    # Blogs, Events, Webinars, Success Stories, Newsroom — now generated by
    # build.py from Markdown content (see content/*/ and build.py)


    print("\n=== All pages generated! ===\n")

    # Count pages
    total = 0
    for root_dir, dirs, files in os.walk(f"{ROOT}/solutions"):
        total += len([f for f in files if f.endswith('.html')])
    for root_dir, dirs, files in os.walk(f"{ROOT}/insights"):
        total += len([f for f in files if f.endswith('.html')])
    print(f"Total pages created: {total}")



if __name__ == "__main__":
    generate()
