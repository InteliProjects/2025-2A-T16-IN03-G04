# Predictive Model Documentation - Inteli

## PerPéTuo

### Group Name: DejaVu

Members:
<table align="center" style="border: none; border-collapse: collapse;">
  <tr>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/bernardolaurindo">
        <img src="/assets/bernardo.png" alt="Bernardo Laurindo Gonzaga">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/henrique-da-r%C3%B3s/">
        <img src="/assets/henrique.png" alt="Henrique de Lima Da Ros">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/leunam/">
        <img src="/assets/leunam.png" alt="Leunam Sousa de Jesus">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://br.linkedin.com/in/lu%C3%ADsa-mangini">
        <img src="/assets/luisa.png" alt="Luísa Mangini">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/marianalacerdareis/">
        <img src="/assets/mariana.png" alt="Mariana Lacerda Reis">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/patrick-murachovsky-3572b3359">
        <img src="/assets/patrick.png" alt="Patrick Natan Murachovsky">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/vitor-ribeiro-ms/">
        <img src="/assets/vitor.png" alt="Vitor Ribeiro de Mattos Silva">
      </a>
    </td>
  </tr>
</table>

## Table of Contents

[1. Introduction](#1-introduction)  
[2. Objectives and Justification](#2-objectives-and-justification)  
[3. Methodology](#3-methodology)  
[4. Development and Results](#4-development-and-results)  
[5. Conclusions and Recommendations](#5-conclusions-and-recommendations)  
[6. References](#6-references)  
[Attachments](#attachments)

## <a name="c1"></a>1. Introduction

#### Business Partner Overview

Fadel Transport and Logistics Ltd. is a large company founded in 2001 in the municipality of Tatuí, in the state of São Paulo, Brazil. It operates in the logistics sector, focusing on urban and industrial distribution services. Currently, the company is present in nine Brazilian states, with fifty branches across the country, in addition to operational units in Paraguay and South Africa. With a workforce of over 5,400 employees and approximately 2,800 vehicles and equipment, Fadel is recognized for its broad geographic coverage and significant market presence. In 2020, it became part of the JSL Group, expanding its participation in both national and international markets.

#### Problem Description

There is a need to understand the frequency of vehicle part replacements within the company's fleet. The analysis must consider different branches, cost centers, and vehicle models. The lack of a systematic understanding of this behavior has been noted as a challenge that may hinder the identification of operational patterns and directly impact cost control and maintenance management efficiency. The objective is to identify patterns and trends that may support cost reduction, improve parts replacement planning, and optimize maintenance schedules. Based on the available historical data, the analysis is expected to provide insights to support more informed decision-making in maintenance operations, reducing downtime, increasing operational efficiency, and supporting better negotiations with suppliers.

#### Market Position

Fadel’s positioning is based on offering customized and efficient solutions to its clients. Its main highlights include:

* Tailor-made services: The company focuses on meeting the specific needs of each client, especially in the transportation and distribution of beverages, an area in which the company has a long history and experience.
* Quality and efficiency: Fadel is recognized for its modern infrastructure and qualified team, which aim for efficiency and quality in service delivery. The partnership with TOTVS, initiated in 2014, helped boost the company’s operational efficiency.
* Logistics ecosystem: As part of the JSL Group, Fadel benefits from the expertise of one of the market leaders, expanding its ability to offer a complete logistics ecosystem to clients.
* International expansion: Fadel has demonstrated its pursuit of growth by expanding its operations to other countries, such as Paraguay and, more recently, South Africa.


## <a name="c2"></a>2. Objectives and Justification

### 2.1 Objectives
#### Partner context
Fadel Transport and Logistics Ltd. is a large company with national and international operations, an extensive fleet, and multiple branches. Maintenance management is strategic to ensure fleet availability, operational predictability, and cost control.

#### Problem statement
There is low predictability in the frequency of part replacements by branch, cost center, and vehicle model. This hinders maintenance planning, causes unplanned downtime, pressures inventory (stockouts or tied-up capital), and reduces efficiency in supplier negotiations.

#### Project objective (general)
Develop a predictive analytical solution that estimates, for each vehicle and context (branch/model), the expected interval until the next maintenance/component replacement, supporting preventive planning, standardization across units, and optimization of costs and availability.

#### Specific objectives
- Map wear patterns by vehicle model and branch.  
- Predict the interval (in days) until the next maintenance to support prioritization and planning.  
- Detect anomalies (atypical costs, high replacement frequency at low mileage).  
- Support the standardization of maintenance practices across branches.  
- Provide inputs for inventory management (minimum levels, replenishment, critical items).  
- Produce operational and executive reports for decision-making.  

#### KPIs (success indicators)
- Reduction in maintenance costs (% vs. historical baseline).  
- Reduction in fleet downtime (% of unavailable vehicle hours).  
- Forecast accuracy/MAE of the interval (days) until maintenance.  
- Urgency classification accuracy (e.g., ≥ 70–75% precision for “Urgent” cases).  
- Reduction in emergency purchases (% and financial volume).  
- Reduction in stockouts (%) and tied-up capital in parts (%).  
- Increase in adherence to preventive maintenance windows (% of preventive vs. corrective maintenance).  

#### Alignment with business value
The objectives prioritize measurable results (costs, availability, inventory) and standardization across units, enabling Fadel to transform historical data into high-impact preventive actions with governance and scalability.


### 2.2 Proposed Solution

#### Model:

We used K-Nearest Neighbors Regressor (KNN) model with a pipeline including normalization and hyperparameter tuning via GridSearchCV.

#### How it works:

The model identifies patterns among vehicles with similar characteristics (manufacturer, age, previous maintenance type, mileage, etc.) and uses this “group of neighbors” to predict the expected interval in days until the next maintenance.

#### Problem it solves:

Enables anticipation and planning of vehicle maintenance, reducing unexpected failures, increasing availability, and lowering operational costs.

#### Objectives achieved:

Efficiency → practical and reliable preventive maintenance forecasting.

- Efficiency → practical and reliable preventive maintenance forecasting.

- Risk reduction → fewer unplanned breakdowns, improved safety.

- Cost optimization → workshop and spare parts planning based on accurate forecasts.

- Scalability → methodology applicable to different manufacturers, models, and even other types of assets.

Scalability → methodology applicable to different manufacturers, models, and even other types of assets.

### 2.3 Justification

The proposed solution consists of developing a predictive model based on Fadel’s maintenance and cost records. This model will analyze historical data related to parts, work orders, vehicle use, and expenses to identify patterns and generate forecasts.

The adoption of a **supervised predictive model** trained on maintenance history (vehicle model, mileage, replaced parts, costs, and branch) is the most suitable approach for Fadel’s context because:  

- It directly aligns with the goal of anticipating replacement frequency by model and unit.  
- It standardizes and compares practices across branches, reducing variations and inconsistencies.  
- It converts historical data into operational decisions regarding inventory, budgeting, and maintenance schedules.  

---

### **Application Potential**
- **Scalability:** applicable to all branches and vehicle families, incorporating new variables and time periods as the dataset evolves.  
- **Prescriptive evolution:** results can inform preventive maintenance policies, risk maps by clusters, and scenario simulations (what-if analysis).  
- **Integration:** compatible with ERP/BI integration, generating reports by part, supplier, and unit for management and auditing purposes.  

---

### **Expected Benefits**
- **Cost reduction:** fewer emergency purchases and rework; more effective negotiation of critical items (e.g., tires, batteries).  
- **Increased fleet availability:** reduced downtime through accurate maintenance scheduling and alignment with operations.  
- **Inventory optimization:** replenishment based on risk and predicted frequency, reducing tied-up capital and stockouts.  
- **Standardization and governance:** uniform practices across branches, comparative visibility, and cost audit trails.  
- **Anomaly detection:** alerts for unexpected patterns (e.g., high replacement rate at low mileage or atypical costs per part/supplier).

---

### **Key Differentiators of the Proposed Solution**
- **Granularity by model and branch:** specific recommendations increase precision and operational alignment.  
- **Explainability and clear metrics:** evaluated through technical metrics (*Accuracy, Precision, Recall, F1*) and business metrics (*cost reduction, operational efficiency, temporal accuracy*).  
- **Data robustness:** pipeline with missing data handling, outlier treatment, encoding, and normalization, as described in this documentation.  
- **Regulatory compliance (LGPD):** documented practices ensure responsible and secure data usage.  
- **Low initial cost and fast adoption:** developed in Colab, with the possibility of future migration without technological lock-in.  

---

### **Summary**
The solution stands out by transforming operational data into actionable forecasts, delivering measurable gains in cost efficiency, fleet availability, and governance in the short term, while establishing a scalable foundation for analytical evolution in the medium and long term.


## <a name="3-methodology"></a>3. Methodology

#### CRISP-DM Methodology

According to (Chapman et al., 2000) ¹, the **CRISP-DM (Cross-Industry Standard Process for Data Mining)** methodology represents one of the most established standards for organizing data mining and data science projects. It provides a structured yet flexible framework that guides analysts through all stages of the knowledge discovery process. As emphasized by (Shearer, 2000)², CRISP-DM is designed to be iterative rather than linear, allowing revisits to previous phases whenever new insights arise or issues are detected. More recent studies, such as (Shimaoka, Ferreira and Goldman, 2024)³, reaffirm the methodology’s relevance in the context of modern data science projects that require adaptability, reproducibility, and integration with machine learning practices.

The methodology is structured into six major stages that cover the entire data analysis lifecycle:

### 1. Business Understanding

As stated by (Chapman et al.,2000)¹, this stage defines the project objectives and requirements from a business perspective. The main goal is to understand the problem context, outline the project scope, and translate strategic needs into analytical tasks.

### 2. Data Understanding

At this stage, the available data are initially collected and explored to identify relevant characteristics, assess quality, and detect potential issues. (Shearer, 2000)² notes that this process is essential to ensure that subsequent stages rely on accurate and representative information.

### 3. Data Preparation

This stage refers to organizing and transforming the data into a suitable format for modeling. It involves consolidating, formatting, and selecting variables that best represent the phenomena under study, ensuring consistency and reliability across datasets.

### 4. Modeling

According to (Wirth and Hipp, 2000)⁵, this is where appropriate analytical or machine learning techniques are selected to develop predictive or descriptive models. Multiple modeling approaches may be tested and iteratively refined in this phase.

### 5. Evaluation

In this stage, the results of the modeling phase are critically analyzed to determine whether the models meet the initial business and analytical goals. (Studer et al.,2020)⁴ highlight the importance of systematic validation to ensure that the model is both accurate and interpretable within the business context.

### 6. Deployment

Finally, (Shimaoka et al., 2024)³ emphasize that the deployment phase involves integrating the developed models or insights into operational systems, enabling organizations to make data-driven decisions and continuously monitor performance over time.

## <a name="c4"></a>4. Development and Results

### 4.1. Problem Understanding

#### 4.1.1. Industry Context

Fadel Transportes operates within the logistics industry, an essential sector that handles the transportation, storage, and distribution of goods. The company is a player in this market, especially after its full acquisition by JSL—one of the largest logistics companies in Latin America—which has consolidated its presence and expanded its operations.

**Major Market Players and Potential Competitors:**
1) Viação Cometa S. A.

https://www.econodata.com.br/maiores-empresas/sp/transporte-caminhoes-ferrovia
61.084.018/0001-03VIACAO COMETA S A

2) C S Brasil
10.965.693/0001-00CS BRASILCS BRASIL TRANSPORTES DE PASSAGEIROS E SERVICOS AMBIENTAIS LTDA.


3) Nella Buss
40.514.932/0001-77NELLA BUSNELLA SERVICES LTDA

**Business Model:**
Fadel has a B2B business model, in Fadel's case this B2B occurs with the provision of cargo transportation services for other companies.

**5 Porter's Force**

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - 5 Porter's Force - FADEL</p>
<img src="../assets/5_porter's_force.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---

Porter's Five Forces is a framework for analyzing a company's industry competition. It helps to understand the competitive intensity and potential profitability of a market.

The five forces are:

* Rivalry Among Competitors: This force examines the level of competition and the number of competing companies in the market.
* Bargaining Power of Customers: This force assesses how much influence customers have over prices and service quality.
* Threat of New Entrants: This force considers how easy or difficult it is for new companies to enter the market.
* Bargaining Power of Suppliers: This force analyzes the influence that suppliers have on the costs and terms of a company.
* Threat of Substitute Products or Services: This force evaluates the likelihood of customers finding a different product or service that can replace what is being offered.

**Actual market cenary:**

Acordding with: https://www.grupotpc.com/blog/logistica-no-brasil/

The Current Logistics Scenario in Brazil
In a state of continuous transformation, Brazilian logistics is keeping pace with the growth of e-commerce and the country's drive for greater integration into the global market. In fact, in 2024, the e-commerce sector reached record sales levels.

Road transport remains the main pillar of the nation's logistics, standing out for its flexibility and ability to reach more remote regions. The country has a road network of over 75,800 kilometers, which, according to the CNT (National Transport Confederation), handles 65% of all transported cargo. However, it is worth noting that other modes, such as rail and waterways, also hold significant potential.

Another key point, according to the most recent data from the Institute of Logistics and Supply Chain (ILOS), is that logistics costs accounted for 18.4% of the national GDP, with transportation making up 9.30% of this total.

Alongside all this, digital transformation is a prominent trend in Brazilian logistics. Companies in the sector are increasingly modernizing, which is contributing to a significant improvement in service quality and the segment's overall performance.

**10 trends for logistics in Brazil in 2025**
This could be a major milestone for the evolution of logistics in Brazil. The expectation is that technologies and strategies that are already being used abroad will reach the routine of companies and promote a general improvement in results and operations.
Below, we list 10 trends that should appear throughout the year. Stay with us and check what makes sense to adapt and implement in your operation!

_Artificial Intelligence (AI) and Big Data_
Data is at the center of business decisions and will certainly be present in logistics in 2025. Here, we highlight the integration of Artificial Intelligence with Big Data to predict demands, adjust inventories in real time, and improve logistics planning.
For example, predictive analyses based on historical data and consumer behaviors can inform strategic decisions, reducing costs and improving customer experience.
_Digitization and Advanced Automation_
Major retailers are in a constant race to make their distribution centers and warehouses more responsive, resilient, and reliable. And one of the most efficient ways to achieve this is through digitization and advanced automation.
In pursuit of greater supply chain visibility, we will see significant innovations in factors such as:
management systems integration;
goods tracking;
real-time communication;
cloud solutions.

_Blockchain for Transparency_
Blockchain technology is being used to track goods accurately and transparently. Each step of the process is precisely recorded, which is essential for highly regulated sectors such as food and pharmaceuticals.
In practice, blockchain drives data security in logistics in various ways:
traceability: tracking the product from origin to the consumer's hands;
fraud prevention: secure and transparent transactions;
secure documentation storage: controlled access for authorized users.


#### 4.1.2. SWOT Analysis

&emsp; The SWOT Matrix (Strengths, Weaknesses, Opportunities, and Threats) is an essential strategic tool for assessing the partner's competitive position. It helps identify internal strengths and weaknesses, as well as external opportunities and threats that impact performance. By applying this analysis, Fadel gains a clearer view of its market positioning. (Salesforce, 2024).

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - SWOT Analysis - FADEL</p>
<img src="../assets/SWOT2.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---


#### Strengths

1. **Strong market reputation:** Fadel is well recognized in the transportation and logistics sector, which contributes to customer loyalty and the acquisition of new contracts.

2. **Robust fleet and international presence:** The company has a large-scale logistics structure and operates outside Brazil, enhancing its competitiveness.

3. **Qualified team:** Experienced and skilled professionals ensure efficient execution of logistics services.

4. **Strategic partnerships:** Solid relationships with key clients and the JSL/SIMPAR group strengthen the company's business and operational base.

#### Weaknesses

1. **Dependence on the parent company:** Being directly tied to the controlling group may limit decision-making autonomy in some strategic contexts.

2. **Low profit margins:** The logistics sector often operates with tight margins, requiring strict cost control and operational efficiency.

3. **High fixed costs:** Maintaining the fleet and logistics infrastructure involves high and ongoing expenses.

4. **Complex operations:** The variety of logistics services and broad geographic coverage present management and operational control challenges.

#### Opportunities

1. **Expansion into new markets:** There is potential to grow in regions not yet served or in new logistics segments.

2. **Demand for innovative solutions:** The market increasingly seeks agility, traceability, and intelligent logistics, areas where Fadel can stand out through innovation.

3. **Digitization and new technologies:** Adopting technologies such as IoT, Big Data, and automation can improve efficiency and offer competitive advantage.

4. **New partnerships and market niches:** Collaborating with startups, specialized logistics operators, and tech companies can diversify operations and reduce risks.

#### Threats

1. **Rising fuel and operational costs:** Rising fuel and operational costs pose a significant threat to profitability.

2. **Economic instability:** Market fluctuations can affect demand for logistics services and increase operational costs.

3. **Regulatory risks:** Changes in transportation and logistics legislation can directly impact business models.

4. **Rapid technological changes:** Fast-paced technological advances require constant updates to stay competitive.

---

&emsp; Final considerations
Based on this SWOT analysis, Fadel Transport can strengthen its market position by investing in innovation, technology, and service diversification. Its current strong positioning, supported by strategic partnerships and a qualified team, provides a solid foundation to face the challenges of a constantly evolving sector. At the same time, it is crucial to seek greater operational efficiency and flexibility in response to economic risks and growing competition. The adoption of digital tools and entry into new market niches can be key differentiators to ensure sustainability and continued growth.

#### 4.1.3. General Solution Planning

The data provided by Fadel comes directly from the maintenance department and covers all of the company's branches, spanning the period from January 2023 to the present. Each record represents an individual maintenance event or part replacement and includes a rich set of information for analysis, such as:

* Vehicle license plate
* Model
* Mileage at the time of maintenance
* Responsible branch
* Type of part replaced
* Intervention date
* Associated accounting account
* Quantity used
* Total service cost

This data originates from Fadel's internal system, is continuously updated, and ensures traceability for historical and comparative analyses between branches, vehicle models, and types of parts.

The solution proposed by the DejaVu team for Fadel involves building a supervised predictive model. This model aims to meet Fadel's needs by optimizing and personalizing fleet maintenance planning, in addition to predicting trends in parts and component replacement.

The supervised model will analyze correlations between a comprehensive set of variables to identify wear patterns and abnormal behavior. These variables include:

* Year of manufacture
* Vehicle family and model
* Type and frequency of maintenance
* Replaced parts and quantities
* Total service cost
* Branch information

**Risk group identification:** The analysis must correctly identify groups of vehicles with specific maintenance needs, allowing the creation of targeted maintenance schedules.
This detailed analysis is fundamental for creating predictions that identify the optimal timing for replacing specific parts by vehicle model and branch.

The predictive analysis-based solution proposed by our team can be used by the company in many ways as a basis for creating new preventive maintenance programs, personalizing maintenance schedules, and mapping operational risks. In this way, management based on the solution allows an effective response to fleet maintenance needs and aims to continuously improve the company's operational efficiency initiatives.

First, management can base itself on insights obtained with the predictive model to create targeted maintenance schedules, ensuring the personalization of programs to serve different groups of vehicles and branches, while maintaining scalability and efficiency. Additionally, the corporation can develop a risk map, based on wear patterns and failures, to prioritize interventions based on the severity and frequency of vehicle maintenance problems. In this way, the initiative provides a comprehensive and preventive view of fleet maintenance needs, in addition to supporting the company in its operational efficiency strategy and its commitment to fleet availability.

To evaluate the success of the proposed model for Fadel, success criteria were used, which define goals to be achieved for the model to work as expected. The success criteria developed by the team can be observed below:

**Success Criteria:**

* **Prediction accuracy:** The model must be able to accurately predict wear patterns and maintenance behaviors of fleet vehicles.
* **Risk group identification:** The analysis must correctly identify groups of vehicles with specific maintenance needs, allowing the creation of targeted maintenance schedules.
* **Adaptability and Scalability:** The model must be able to provide insights for creating programs adapted to different groups of vehicles and branches, while maintaining scalability.

In addition to success criteria, evaluation metrics were defined, allowing the quantification of model performance through mathematical functions that assess the model's error and accuracy capacity, which can be observed below:

- **Cost reduction:** Measures the percentage decrease in maintenance costs after model implementation.
- **Operational efficiency:** Evaluates the increase in fleet availability and reduction in unplanned downtime.\

**Performance Metrics:**

* **Accuracy:** Measures the proportion of correct predictions made by the model.
* **Precision:** Evaluates the proportion of correct positive predictions relative to total positive predictions.
* **Recall:** Measures the model's ability to correctly identify all positive cases.
* **F1-Score:** Balance between precision and recall, useful when there is an imbalance between classes.

**Specific Metrics for Predictive Maintenance:**

* **Cost reduction:** Measures the percentage decrease in maintenance costs after model implementation.
* **Operational efficiency:** Evaluates the increase in fleet availability and reduction in unplanned downtime.
* **Temporal accuracy:** Measures the accuracy of timing predictions for parts replacement.

In summary, success criteria were developed for our model according to what was proposed by the partner company and their expectations regarding the project, and evaluation metrics were chosen that provide, mathematically, a perspective on model performance. Therefore, success criteria and evaluation metrics are fundamental to ensure that predictive models are not only technically competent, but also relevant and productive for the business or application they are intended for.

#### 4.1.4. Value Proposition Canvas

The Value Proposition Canvas is a strategic tool that supports organizations in structuring their value offerings around customer needs and expectations. It builds on the concept of the Value Proposition, initially developed by Lanning and Michaels (1988), which emphasizes the importance of delivering a superior combination of benefits that matter to the customer. By mapping customer jobs, pains, and gains alongside products, pain relievers, and gain creators, the canvas encourages a customer-centric approach to innovation and market alignment.

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Value Proposition Canvas - FADEL</p>
<img src="../assets/valuePropositionCanvas.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

Currently, Fadel's fleet maintenance management faces challenges related to unpredictability in parts wear, inefficient replacements (either premature or delayed), and difficulty standardizing procedures across branches. These issues hinder operational predictability, increase costs, and complicate data-driven decision-making.

To address these pain points, a predictive model is being developed based on historical maintenance data. Unlike traditional approaches that rely on manual records or isolated insights, this solution applies data intelligence to forecast part replacements, identify off-pattern behaviors, and standardize maintenance practices across branches.

The proposal directly supports the needs of the maintenance and fleet management teams, enabling a clear view of wear patterns by vehicle model and branch, forecasts of replacement needs, and reports with estimated future costs and maintenance timelines.

The main expected benefits include: reduction of operational losses, smarter maintenance planning, optimization of parts inventory, process standardization, and improved efficiency in fleet operations. As a result, the company will be able to reduce costs, minimize errors, and make more precise, strategic decisions based on real data.

#### 4.1.5. Risk Matrix

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Risk Matrix - FADEL</p>
<img src="../assets/riskMatrix04right.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

**Threats**

**1. Scope change by partner**
**Probability:** 15%
**Impact:** Moderate
During development, significant changes in requirements by Fadel may impact timeline and deliveries. This would require rework and possible compromise of the final quality of the predictive model.
**Mitigation:** Document and validate requirements in detail in the initial phase, establish a formal change management process with necessary approvals, maintain frequent communication with stakeholders to identify changes in advance and negotiate timeline/scope adjustments when necessary.

**2. Failed time estimation of activities**
**Probability:** 35%
**Impact:** Moderate
Errors in temporal planning of model development tasks may result in delivery delays and team overload, affecting the adequate execution of the predictive maintenance project.
**Mitigation:** Establish weekly meetings for planning and backlog review, use techniques such as planning poker to collectively estimate task effort, maintain a safety margin in the schedule and continuously adjust estimates based on team velocity.

**3. Inefficiency of questions in kick-off**
**Probability:** 25%
**Impact:** High
Inadequate or insufficient questioning in the initial meeting may leave gaps in understanding essential requirements of the predictive maintenance project, especially regarding historical data and operational needs.
**Mitigation:** Prepare a detailed roadmap of technical and business questions before kick-off, internally validate questions with the team, and maintain an open channel with the partner for subsequent clarifications via email or complementary meetings.

**4. Team communication problem**
**Probability:** 40%
**Impact:** High
Internal communication failures may generate divergent interpretations of predictive maintenance requirements and misalignment in model functionality development.
**Mitigation:** Commit to short daily meetings (daily meetings), document decisions made, use persistent communication tools (Slack/WhatsApp) and maintain updated Kanban board for task visibility.

**5. Insufficient or low-quality data**
**Probability:** 20%
**Impact:** Very high
Limited availability of historical maintenance data or data with inconsistencies may compromise the quality and accuracy of the predictive model, directly affecting its effectiveness.
**Mitigation:** Conduct detailed exploratory analysis of data from the beginning, establish data quality criteria, work together with Fadel's IT team to improve data collection and implement data validation processes.

**Opportunities**

**1. Provision of realistic maintenance data**
**Probability:** 60%
**Impact:** Very high
Access to complete historical maintenance data from Fadel's fleet, allowing the development of a more accurate solution aligned with the company's practical needs.

**2. Provision of real report template**
**Probability:** 45%
**Impact:** High
Availability of report models used by Fadel facilitates the standardization and adaptation of the system to existing maintenance management practices.

**3. Extra classes on technologies to be used**
**Probability:** 70%
**Impact:** Very high
Additional support in learning machine learning and predictive analysis technical tools increases the team's capacity to develop a robust and innovative solution.

**4. Identify innovative solutions**
**Probability:** 65%
**Impact:** Moderate
Possibility of creating unique functionalities that add value to the predictive maintenance process, differentiating the product in the logistics solutions market.

**5. Direct access to end users**
**Probability:** 50%
**Impact:** High
Possibility of interacting directly with Fadel's maintenance managers and fleet analysts to validate requirements and receive real-time feedback during development.

With this analysis, the group acquires a comprehensive view of the points that should receive greater attention, mitigating problems that may prevent the project from progressing and enabling the exploitation of opportunities that previously might not have been so evident. Thus, a successful conclusion of the predictive maintenance model for Fadel Transport is possible.

#### 4.1.6. Personas

Personas are semi-fictional representations of your ideal customer. They are created based on real data about the behavior, demographic characteristics, personal stories, motivations, goals, and challenges of your current or potential customers. The goal is to give your audience a face, a name, and a personality, making it more real and tangible. Here we have some examples:

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Persona - FADEL</p>
<img src="../assets/Persona1_vitor lacerda.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Persona - FADEL</p>
<img src="../assets/Persona2-Bernardo Deluxe.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Persona - FADEL</p>
<img src="../assets/Persona3_Henrique Thaisa.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

#### 4.1.7. User Journeys

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Persona - FADEL</p>
<img src="../assets/Userjourney.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

The User Journey Map of Vitor Lacerda, Regional Maintenance Manager, illustrates the main challenges he faces in his daily routine when dealing with fleet maintenance without predictive support.

**1. Unexpected breakdown of part or vehicle**  
Failures occur suddenly, generating unplanned costs. Vehicle downtime directly impacts delivery schedules, creating delays and inefficiencies.

**2. Check availability**  
Vitor calls or messages the team to check if the required part is in stock. If it is unavailable, he must wait for purchase and delivery, which causes longer delays and extends the vehicle’s downtime.

**3. Maintenance**  
Repairs are scheduled urgently, often involving higher labor costs. During this period, the vehicle remains idle, reducing fleet availability and increasing operational expenses.

**4. Registration**  
All maintenance activities are recorded manually in spreadsheets. Since information is not always updated in real time, this process leads to planning gaps and makes it difficult to maintain accurate control.

**Pain points (summary):**

- High unpredictability of failures.
- Extra costs due to urgent purchases and emergency repairs.
- Difficulty in planning maintenance across multiple branches.
- Financial pressure caused by unforeseen failures.

This journey highlights the inefficiencies and unpredictability of the current scenario, reinforcing the need for a predictive model to optimize decisions and improve planning.

#### 4.1.8. Privacy Policy - Compliance with LGPD (Law No. 13.709/2018)

**Project - PerPeTuo:** Predictive Maintenance  
**Team / Group:** DejaVu  
**Partner / Company:** Fadel Transport and Logistics Limited

**1. General information**  
This predictive model solution is committed to protecting the privacy and personal data of all users, in accordance with the Brazilian General Data Protection Law (LGPD – Law No. 13.709/2018). The following principles and practices guide the collection, processing, storage, and sharing of personal data within the scope of this project.

**2. Collected data**  
Personal data is collected strictly for the purposes of developing, training, and validating the predictive model, as described in this documentation. Only data necessary for achieving the project's objectives will be processed.

**3. Purposes of processing**  
Personal data are processed only for purposes strictly necessary to develop, train, validate, and document the predictive maintenance model, including:

- Building and validating predictive models for part replacement;
- Generating aggregated reports and analyses by branch and vehicle model;
- Detecting anomalies and supporting operational decision-making;
- Project documentation and reproducibility.

**4. Legal basis**  
All data processing activities are based on legitimate grounds provided by the LGPD, such as the execution of contracts, compliance with legal or regulatory obligations, and the regular exercise of rights in judicial, administrative, or arbitration proceedings.

**5. Roles and responsibilities**  
In compliance with the LGPD, the following roles and responsibilities are defined:

- **Controller (Fadel Transport and Logistics Ltd.):** Determines the purposes and means of processing personal data.
- **Processor (Group DejaVu – PerPeTuo Project):** Processes personal data strictly on behalf of the Controller and according to its instructions.
- **Data Protection Officer (DPO):** Ensures compliance with LGPD, receives and responds to data subject requests, and communicates with the supervisory authority.
- **Data Subjects:** Individuals whose personal data are collected, stored, or processed within the project, holding all rights established by LGPD.

**6. Data minimization and limitation**  
The project ensures that only the minimum amount of personal data required for the intended purposes is collected and processed. Whenever possible, pseudonymization and anonymization techniques are applied to reduce re-identification risk.

**7. Data retention**  
Personal data will be retained only for the period necessary to fulfill the purposes described, or as required by law. After this period, data will be securely deleted or anonymized.

**8. Data sharing**  
Personal data will be shared only when strictly necessary, for example:

- Technical subprocessors (cloud providers, computation services) under contract and confidentiality obligations;
- Regulatory or judicial authorities when required by law;
- With explicit consent of the data subject.

All subprocessors will be contractually bound to provide protection consistent with the LGPD.

**9. Security measures**  
We implement appropriate technical and organizational measures to protect personal data, including:

- Access controls and authenticated accounts for development environments;
- Use of pseudonymization and anonymization when suitable;
- Secure handling of credentials and secrets;
- Logging and audit records for processing activities.

Appropriate technical and organizational measures are implemented to protect personal data against unauthorized access, accidental or unlawful destruction, loss, alteration, communication, or any form of improper or unlawful processing.

**10. Data subject rights**  
Data subjects have the rights set out in the LGPD, including:

- Confirmation of processing;
- Access to personal data;
- Correction of incomplete, inaccurate, or outdated data;
- Anonymization, blocking, or deletion of unnecessary or excessive data;
- Portability of data;
- Withdrawal of consent;
- Information about data sharing.

**How to exercise rights:** Send requests to **jose.goncalves@fadeltransportes.com.br** with subject line: `LGPD Request — [Short description]`. Provide minimum information for identity verification. We will respond within the timeframes required by applicable law.

**11. Data Protection Officer (DPO) / Responsible**

- **Name:** Jose Gentil Goncalves
- **Email:** jose.goncalves@fadeltransportes.com.br

(Replace with the actual contact details for the project's DPO or person responsible for data protection.)

**12. Incident response and breach notification**  
If a security incident occurs that may pose risk or damage to data subjects, the Project will promptly:

1. Contain and mitigate the incident;
2. Assess impact and root cause;
3. Notify the appropriate supervisory authority and affected data subjects when required by law;
4. Document the incident and corrective actions taken.

**13. Updates to this policy**  
This policy may be updated to reflect changes in legislation or Project practices. The current version and last revision date will be published here, in this file.

### 4.2. Data Understanding

#### 4.2.1. Data Exploration

Our primary goal in this phase was to perform an initial exploration to uncover patterns, identify data quality issues, and validate key business assumptions about the fleet's maintenance profile. The analysis covered two primary datasets: SERVICE_ORDER_BASE.xlsx and VEHICLES_BASE.xlsx.

Variable Identification and Classification

We began by classifying the columns to guide our analysis. A critical distinction was made not just between data types (e.g., numeric, text) but also their functional role. For instance, some numeric columns like MANUFACTURE_YEAR are better treated as categorical features for certain analyses.

| Variable Name | Data Type | Classification | Description |
| :--- | :--- | :--- | :--- |
| **SERVICE_ORDER_ID** | `int64` | Identifier | Unique ID for each service order. |
| **VEHICLE_ID** | `int64` | Identifier | Unique ID for each vehicle. |
| **TOTAL_COST** | `float64` | Numerical | The total financial cost of a service order. |
| **MILEAGE** | `int64` | Numerical | Vehicle mileage at the time of maintenance. |
| **MAINTENANCE_TYPE** | `object` | Categorical | Type of maintenance (e.g., Corrective, Preventive). |
| **MANUFACTURER** | `object` | Categorical | The vehicle manufacturer. |
| **MANUFACTURE_YEAR** | `int64` | Numerical/Cat. | Year the vehicle was manufactured. |
| **PART_NAME** | `object` | High-Cardinality | Specific name of the part replaced. |

Initial Data Health Check

A descriptive statistics summary (.describe()) served as a data health check. This initial scan immediately revealed two key areas needing attention in the preprocessing stage:

1. Outliers: Cost-related variables, such as TOTAL_COST, showed a significant spread between the mean and median, with high maximum values, confirming the presence of extreme outliers.

2. Missing Values: Several columns contained nulls, which would require an imputation strategy before modeling.

Exploratory Analysis and Key Insights
We generated several visualizations to investigate core business questions. Each chart was designed to test an assumption or uncover a new pattern.

1. How do costs differ between planned and unplanned maintenance?
To answer this, we created a boxplot comparing cost distributions.

<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Outliers of Data Exploration</p>
<img src="extras\dataExplorationOutlier.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---

Insight: The chart confirms that corrective maintenance is significantly more expensive than preventive work. More importantly, its cost distribution has a much wider variance, indicating financial unpredictability and risk. This validates the business case for investing in proactive maintenance programs.

2. Which vehicle manufacturers require the most maintenance?
A bar chart was used to visualize the total number of service orders per manufacturer.
<div align="center" style="margin-bottom: 1em;">
<p style="margin-bottom: 0.3em; font-style: italic;"><strong>Figure x</strong> - Total number of service orders per manufacturer</p>
<img src="extras\barChartDE.png"><br />
<p style="margin-top: 0.3em; font-size: 0.9em; font-style: italic;">
    Font: Grup DejaVu, Faculty Inteli 2025.
</p>
</div>

---

Insight: The analysis highlighted a small group of manufacturers that account for a disproportionately high volume of maintenance orders. This finding suggests an opportunity for deeper analysis into specific models or production years from these brands.

3. What are the highest-impact costs at the component level?
We charted the top 20 most expensive parts by their average unit value.

#### 4.2.2. Data Preprocessing

To ensure consistency and quality, the following preprocessing steps were applied:

**Handling Missing Values**


- **Numerical variables**: Median imputation was chosen to fill missing values, as it is robust to the outliers we identified.

- **Categorical variables**: Missing values were filled with a distinct "UNKNOWN" category, allowing the model to treat them as a separate class.

- Columns with **>60% missing values** were flagged as candidates for removal.

- **Feature Removal**: Feature Removal: Columns with over 60% missing values were removed, as their predictive value was likely compromised.

**Outlier Detection and Treatment**

- We applied the IQR (Interquartile Range) method to identify extreme values. Instead of removing these records, which could lead to data loss, we applied Winsorization. This technique caps the extreme values at a specified percentile (e.g., the 95th), mitigating their influence while preserving the record.

- Instead of dropping records, **Winsorization** (clipping values within IQR limits) was applied.

- This preserved the dataset while reducing distortions caused by extreme values.

**Feature Transformations**

* Encoding: We used two strategies based on the nature of the categorical variables:

    * One-Hot Encoding: Applied to low-cardinality features (MAINTENANCE_TYPE) to create binary columns without implying an ordinal relationship.

    * Label Encoding: Used for high-cardinality features (PART_NAME) where creating thousands of columns would be impractical.

* Scaling: All numerical features were scaled using StandardScaler. This normalizes the data to have a mean of 0 and a standard deviation of 1, ensuring that features with large scales (like mileage) do not disproportionately influence the model's learning process.

- **Encoding:**

  - Low-cardinality categorical variables - OneHot Encoding.

  - High-cardinality variables (e.g., asset names) - Label Encoding.

- **Normalization / Scaling:**

  - Applied **StandardScaler (Z-score normalization)**.

  - Ensures all features have mean 0 and standard deviation 1.

  - Preserves the shape of the distribution but aligns variables to the same scale.

#### 4.2.3. Hypotheses

Based on the data and business context, the following hypotheses were formulated:

**1. Vehicle age × Maintenance cost**

- H0 (Null Hypothesis): There is no statistically significant relationship between a vehicle's age and its total maintenance cost.

- H1 (Alternative Hypothesis): There is a statistically significant relationship between a vehicle's age and its total maintenance cost.

- Rationale: We aim to statistically validate the common assumption that older vehicles are more expensive to maintain.

**2. Mileage × Part replacement frequency**

- H0: Vehicle mileage has no effect on the frequency of part replacements.

- H1: Vehicle mileage directly affects the frequency of part replacements.

- Rationale: This tests the direct link between vehicle usage and component wear, a core concept in predictive maintenance.

**3. Maintenance type × Average cost**

- H0: There is no significant difference in the average cost of preventive versus corrective maintenance.

- H1: There is a significant difference in the average cost of preventive versus corrective maintenance.

- Rationale: Our EDA strongly suggested a cost difference; this hypothesis aims to confirm it with statistical rigor.

Below, you can access the code that generated all the insights and changes for the analysis performed.

[.ipynb file](../notebooks/Deliavable_2°_Module.ipynb)

### 4.3. Data Preparation and Modeling

**Supervised Model**

Our project follows a supervised modeling approach, since we have a defined target variable: the number of days until the next maintenance `DAYS_BETWEEN_MAINTENANCE`.

In this section, we briefly summarize the steps.

- Data organization: The dataset was preprocessed, filtered to include only active assets, and then split into training and test sets for model evaluation.

- Problem modeling: Feature engineering included variables such as `LAST_KM`, `MAINTENANCE_COUNT`, `VEHICLE_AGE_DAYS`, and categorical encodings (manufacturer, tier, and maintenance type). The target variable was derived as the interval in days between the last and the second-to-last maintenance event.

- Model metrics: We present three performance metrics (MAE, RMSE, and R²), which allow both error interpretation in days and explanatory power of the models.

- Candidate model: Two baseline models were tested (Linear Regression and Random Forest). Their results are discussed in the notebook, with insights into prediction accuracy and possible improvements.

For details on implementation, metrics, and discussion, please refer to the notebook [Model_v01.ipynb](../notebooks/Model_v01.ipynb)

### 4.4. Model Comparison

#### Overview

To select the best predictive model for maintenance interval forecasting, we compared four main approaches: Linear Regression (with regularization), K-Nearest Neighbors (KNN), Random Forest, and Gradient Boosting (XGBoost). Each model was evaluated using MAE, RMSE, and R², with additional business-focused metrics such as urgency classification and tolerance accuracy.

Evaluation Metrics
To quantify the model's performance, we used the following regression metrics, calculated on the test set (data that the model did not see during training):

**MAE (Mean Absolute Error):**
Interpretation: It is the most straightforward and easily communicable metric. It represents the average prediction error in days. An MAE of 15, for example, means that, on average, the model’s predictions are off by 15 days. The goal is to have the lowest possible MAE.

**RMSE (Root Mean Squared Error):**
Interpretation: Similar to MAE, but penalizes larger errors more significantly. A large difference between RMSE and MAE may indicate that the model is making some predictions far from the true value.

**R² (Coefficient of Determination):**
Interpretation: Indicates the percentage of variation in the days between maintenance that the model can explain with the available features. It ranges from 0 to 1 (or 0% to 100%), where a value closer to 1 means that the model fits the data better.


#### Linear Regression (Baseline and Regularized)

- **Linear Regression (Baseline):** MAE = 27.92 days, RMSE = 48.54 days, R² = 0.295
- **Lasso:** MAE = 27.81 days, RMSE = 48.73 days, R² = 0.290 (best_params: α=0.1)
- **ElasticNet:** MAE = 27.79 days, RMSE = 49.21 days, R² = 0.276 (best_params: α=0.01, l1_ratio=0.2)
- **Ridge:** MAE = 27.81 days, RMSE = 49.49 days, R² = 0.268 (best_params: α=10)
- **Interpretation:** Linear models provide interpretability but limited accuracy for this non-linear problem. The best linear model (lowest RMSE) was the baseline Linear Regression.

#### K-Nearest Neighbors (KNN)

- **Baseline:** RMSE_train: 0.81, RMSE_test: 37.79, MAE_train: 0.05, MAE_test: 23.77, R²_train: 0.9997, R²_test: 0.5730  
  (Severe overfitting: excellent train, poor test performance)
- **Tuned:** RMSE_train: 29.84, RMSE_test: 34.65, MAE_train: 17.19, MAE_test: 22.06, R²_train: 0.5769, R²_test: 0.6411  
  (After tuning, overfitting reduced and generalization improved)

#### Random Forest

- **Tuned Model:** MAE: 22.30 days, RMSE: 36.67 days, R²: 0.60  
  (Best overall performance, especially in urgency classification: 75% precision for "Urgent" cases)


##### 1. Feature Importance (Random Forest)

Tree-based models, like Random Forest, allow us to measure the importance of each feature based on how much they reduce prediction error (information gain) across all trees.

The plot below shows the most relevant features for predicting the number of days until the next maintenance:

![Feature Importance](../assets/feature_importance.png)

🔹 **Interpretation**  
- **MAINTENANCE_COUNT** and **VEHICLE_AGE_DAYS** are the strongest predictors.  
- Family codes (`ASSET_FAMILY_CODE`) and manufacturer names contribute, but with smaller weights.  
- This matches the business expectation: both the frequency of past maintenance and the vehicle’s age are strong indicators of future maintenance needs.

---

##### 2. SHAP Values

**SHAP (SHapley Additive exPlanations)** provides both global and local interpretability:  
- *Global:* which features matter most overall.  
- *Local:* how each feature contributes to a specific prediction.  

Example below: the dependence plot for `MAINTENANCE_COUNT`.

![SHAP Dependence Plot](../assets/shap_dependence.png)

🔹 **Interpretation**  
- As `MAINTENANCE_COUNT` increases, SHAP values tend to increase, meaning the model predicts more days until the next maintenance.  
- The color gradient shows interactions with another feature (`ASSET_FAMILY_CODE_34`), indicating that the effect of maintenance count depends on the vehicle family.  

---

##### 3. LIME Explanation

**LIME (Local Interpretable Model-agnostic Explanations)** explains a single prediction by approximating the model locally with a simple surrogate (like a linear regression).  
This lets us see exactly which features pushed the prediction up or down for one specific vehicle.

LIME Explanation – Instance Analysis

Predicted Value
| Min (41.30) | Prediction (50.58) | Max (101.68) |
|-------------|---------------------|--------------|

---

Feature Contributions
| Feature                       | Contribution |
|-------------------------------|--------------|
| MANUFACTURER_NAME_MERCEDES BENZ | +27.94      |
| ASSET_FAMILY_CODE_30            | +14.26      |
| ASSET_FAMILY_CODE_4             | +5.50       |
| ASSET_FAMILY_CODE_34            | +5.43       |
| MANUFACTURER_NAME_RENAULT       | +2.90       |
| MANUFACTURER_NAME_SCANIA        | +2.72       |
| TYPE_SECOND_TO_LAST_PREVENTIVE  | +1.94       |
| MANUFACTURER_NAME_VOLKSWAGEN    | +1.16       |
| MANUFACTURER_NAME_FORD          | +1.00       |
| ASSET_FAMILY_CODE_20            | +0.74       |

---

Feature Values (for this instance)
| Feature                         | Value |
|---------------------------------|-------|
| MANUFACTURER_NAME_FORD          | 0.00  |
| ASSET_FAMILY_CODE_30            | 0.00  |
| ASSET_FAMILY_CODE_4             | 0.00  |
| ASSET_FAMILY_CODE_34            | 0.00  |
| MANUFACTURER_NAME_SCANIA        | 0.00  |
| MANUFACTURER_NAME_RENAULT       | 0.00  |
| TYPE_SECOND_TO_LAST_PREVENTIVE  | 0.00  |
| MANUFACTURER_NAME_VOLKSWAGEN    | 0.00  |
| MANUFACTURER_NAME_MERCEDES BENZ | 1.00  |
| ASSET_FAMILY_CODE_20            | 0.00  |


🔹 **Interpretation (example instance)**  
- **MANUFACTURER_NAME_MERCEDES BENZ** (+27.9) and some family codes had the largest positive impact, pushing the predicted days upward.  
- Other manufacturers or codes contributed smaller positive or negative adjustments.  
- The final predicted maintenance interval for this instance was ~50 days.

---

##### 4. Conclusion

By combining these methods, we ensure the model is not a "black box":  
- **Random Forest feature importance** gives a global view of which variables matter most.  
- **SHAP** shows both global impact and detailed local interactions.  
- **LIME** allows clear explanations of individual predictions.  

Together, these explainability tools help validate the model, build trust with stakeholders, and support decision-making in real-world scenarios.

#### Gradient Boosting (XGBoost)

- **Baseline:** CV RMSE: 17.02 (best rounds: 20)  
  TEST: MAE: 11.72, RMSE: 14.84, R²: 0.112
- **Tuning Stages:** - P1: max_depth=6, min_child_weight=1 → CV RMSE: 16.96 (rounds: 7)
  - P2: gamma=0 → CV RMSE: 16.96 (rounds: 7)
  - P3: subsample=0.7, colsample_bytree=0.8 → CV RMSE: 16.74 (rounds: 13)
  - P4: reg_alpha=1, reg_lambda=0.5 → CV RMSE: 16.73 (rounds: 12)
  - P5: learning_rate=0.1 → CV RMSE: 16.73 (rounds: 12)
- **Final XGB Model:** TEST: MAE: 12.05, RMSE: 15.07, R²: 0.085  
  (Despite low test error, R² is low, indicating limited explanatory power for this dataset.)

#### Consolidated Table

| Model                 | MAE (days) | RMSE (days) | R²    | Key Notes                                 |
| --------------------- | ---------- | ----------- | ----- | ----------------------------------------- |
| Linear Regression     | 27.92      | 48.54       | 0.295 | Best linear, but limited for this problem |
| Lasso                 | 27.81      | 48.73       | 0.290 | Regularized, similar to baseline          |
| ElasticNet            | 27.79      | 49.21       | 0.276 | Best_params: α=0.01, l1_ratio=0.2         |
| Ridge                 | 27.81      | 49.49       | 0.268 | Best_params: α=10                         |
| KNN (Tuned)           | 22.06      | 34.65       | 0.641 | Good after tuning, reduced overfitting    |
| Random Forest (Tuned) | 22.30      | 36.67       | 0.60  | Best urgency classification, robust       |
| XGBoost (Final)       | 12.05      | 15.07       | 0.085 | Low R², not robust for this dataset       |

#### Summary

- **Random Forest** is the most robust and interpretable model for this business case, balancing accuracy and explainability.
- **KNN** (after tuning) is competitive but less interpretable.
- **XGBoost** achieved low error but failed to explain variance (low R²), making it less reliable for business decisions.
- **Linear models** serve as a baseline but are not suitable for the complex, non-linear relationships in the data.

---

### 4.5. Evaluation

#### Final Model Selection and Justification

The **Random Forest Regressor (tuned)** was selected as the final predictive solution. This choice is justified by its:

- **Superior accuracy** (MAE: 22.30 days, RMSE: 36.67 days, R²: 0.60)
- **High precision in urgency classification** (75% for "Urgent" cases)
- **Robustness to outliers and non-linear relationships**
- **Interpretability** via feature importance and explainability tools (SHAP, LIME)

This model aligns with business needs (Section 4.1) by providing actionable insights for maintenance planning, supporting personas such as fleet managers and maintenance coordinators. It enables proactive scheduling, resource optimization, and risk mitigation.

#### Contingency Plan

If the model's performance degrades (e.g., due to data drift or operational changes), the following steps are recommended:

1. **Monitor model performance** regularly using MAE and urgency classification accuracy.
2. **Retrain the model** with updated data periodically.
3. **Fallback to simpler models** (e.g., KNN or even linear regression) if Random Forest becomes unreliable.
4. **Manual review**: In critical cases, supplement predictions with expert review.

#### Model Explainability and Hypothesis Testing

- **Explainability:** Feature importance analysis (via Random Forest, SHAP, and LIME) reveals which factors most influence maintenance intervals, supporting transparency and trust.
- **Hypothesis Testing:** The model's results support business hypotheses, such as the influence of vehicle age and maintenance type on service intervals. For example, feature importance confirms that vehicle age and maintenance history are key predictors.

#### Visualizations and Tables

- **Feature Importance Plot:** Visualizes the most influential variables for maintenance prediction.
- **Performance Table:** (See above for consolidated metrics.)

#### Equations

- **MAE:** $ MAE = \frac{1}{n} \sum\_{i=1}^n |y_i - \hat{y}\_i| $
- **RMSE:** $ RMSE = \sqrt{ \frac{1}{n} \sum\_{i=1}^n (y_i - \hat{y}\_i)^2 } $
- **R²:** $ R^2 = 1 - \frac{ \sum*{i=1}^n (y_i - \hat{y}\_i)^2 }{ \sum*{i=1}^n (y_i - \bar{y})^2 } $

---

### 4.5. Evaluation

During the modeling stage, we tested **four supervised learning algorithms**.  
After comparative evaluation, the **KNeighbors Regressor (KNN)** achieved the **best predictive accuracy** in our implementation, and was therefore selected as the final model.  

#### Overview of the Solution
- Model: **KNeighbors Regressor (KNN)** with feature scaling pipeline.  
- Hyperparameters:  
  - `n_neighbors = 9`  
  - `weights = "uniform"`  
  - `metric = "manhattan"`  
- Target variable: **DAYS_BETWEEN_MAINTENANCE** (days between penultimate and last maintenance).  
- Features: built from the **second-to-last maintenance** to prevent data leakage.  


#### Business Alignment (Section 4.1)
- **Reduce downtime** through proactive preventive maintenance scheduling.  
- **Increase operational efficiency** in resource allocation (teams, parts, vehicle availability).  
- **Shift to preventive actions**, reducing emergency costs and SLA risks.  
- **Personas impacted**:  
  - *Operations Manager*: prioritize vehicles with higher maintenance risk.  
  - *Fleet Coordinator*: align routes and stops with deliveries.  
  - *Financial Analyst*: improve predictability of OPEX.  
  - *Workshop Supervisor*: optimize service slots and inventory.
  

#### Performance Evidence (Test Set)
- **R²**: 0.6411 (~64% variance explained).  
- **MAE**: 22.06 days.  
- **Accuracy within tolerance windows**:  
  - ±7 days → 30.35%  
  - ±10 days → 37.31%  
- **Generalization**:  
  - Train R² = 0.577  
  - Train MAE = 17.19  

---

#### Justification for KNN
- **Captures local patterns** of vehicle usage and maintenance.  
- **Robust and simple**: non-parametric, stable after tuning, easy to operate.  
- **Cost-effective**: low deployment effort, integrates easily with pipelines.  


#### Managerial Interpretation
- **R² ~0.64**: strong potential for planning and prioritization.  
- **MAE ~22 days**: suggests using operational windows of ± 10–20 days.  
- **Tolerance accuracy**: supports realistic SLA thresholds.  


#### Business Use of the Solution
1. **Weekly update** of predictions by vehicle.  
2. **Prioritization queues** based on tolerance ranges (0–10 days, 11–20 days, etc.).  
3. **Integration** with workshop scheduling and parts procurement.  
4. **Continuous monitoring** of MAE, R², and tolerance accuracy.  


#### Assumptions and Limitations
- Requires at least **two maintenance records** per vehicle.  
- Sudden operational changes may reduce accuracy (retraining required).  
- Tolerance windows must align with **business SLAs** and capacity.  

## <a name="c5"></a>5. Conclusions and Recommendations

Summarize the main results of your project and provide formal recommendations to your business partner regarding the use of the model. You may include suggestions for extra materials such as a detailed user manual in the "Attachments" section.
Also consider people potentially affected by the model's decisions and provide strategic and ethical recommendations for handling them.

Remove this block at the end

## <a name="c6"></a>6. References

1. LANNING, Michael J.; MICHAELS, Edward G. A business is a value delivery system. McKinsey Staff Paper, no. 41, p. 1–16, 1988. Available at: https://www.mckinsey.com. Accessed on: Aug. 6, 2025.

2. CHAPMAN, P. et al. _CRISP-DM 1.0: Step-by-step data mining guide._ SPSS, 2000. Available at: <https://www.the-modeling-agency.com/crisp-dm.pdf>.
3. SHEARER, C. _The CRISP-DM model: The new blueprint for data mining._ _Journal of Data Warehousing_, v. 5, n. 4, p. 13–22, 2000.
4. SHIMAOKA, E. M.; FERREIRA, C.; GOLDMAN, A. _An Analysis of Data Science Methodologies: CRISP-DM and its Adaptations._ _SBC OpenLib_, 2024. Available at: <https://journals-sol.sbc.org.br/index.php/reviews/article/view/3757>.
5. STUDER, S. et al. _CRISP-ML(Q): A Methodology for Data Science and Machine Learning Projects._ _arXiv preprint_, 2020. Available at: <https://ui.adsabs.harvard.edu/abs/2020arXiv200305155S>.
6. WIRTH, R.; HIPP, J. _CRISP-DM: Towards a Standard Process Model for Data Mining._ In: _Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data Mining._ Springer, 2000.

## <a name="attachments"></a>Attachments

### Normal Distribution and Hypothesis Testing

FADEL Transportadora processes a large volume of fleet-related data daily, including maintenance costs and parts prices. However, the lack of structured organization has led to unexpected financial impacts, particularly in cases of equipment failures or emergency repairs.

To address this, applying mathematical concepts for data analysis, hypothesis testing, and scaling is essential. This approach ensures a solid mathematical foundation that supports accurate calculations and insightful data interpretation.

For a complete understanding, a supplementary file is provided below, containing detailed analyses of normal distribution, hypothesis testing, and variable scaling. It includes all necessary tables, histograms, and comparisons.

[Normal Distribution and Hypothesis Testing](extras/Normality%20&%20Hypothesis.md)
