<h1 align="center">Md. Azizul Haque Sohel</h1>
<h3 align="center">Enterprise Software Engineer · Healthcare, ERP &amp; Business Systems</h3>

<p align="center">
I build and look after the software that hospitals, factories, savings societies and shops run on every day.<br/>
Some of it is new. Some of it is old desktop software I move to the web while it stays in use.
</p>

<p align="center">
  <a href="https://fringebytetech.com/portfolio"><img alt="Portfolio: view live work" src="https://img.shields.io/badge/Portfolio-View%20Live%20Work-7C3AED?style=for-the-badge" /></a>
  <a href="https://wa.me/8801728226580"><img alt="WhatsApp: start a project" src="https://img.shields.io/badge/WhatsApp-Start%20a%20Project-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" /></a>
  <a href="mailto:azizulbcse@gmail.com"><img alt="Email: azizulbcse@gmail.com" src="https://img.shields.io/badge/Email-azizulbcse%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</p>

<p align="center">
  <img alt="Experience: 12+ years" src="https://img.shields.io/badge/Experience-12%2B%20Years-06B6D4?style=flat-square&labelColor=1a1a1a" />
  <img alt="Built: 50+ websites and 20+ software systems" src="https://img.shields.io/badge/Built-50%2B%20Websites%20%C2%B7%2020%2B%20Software%20Systems-7C3AED?style=flat-square&labelColor=1a1a1a" />
  <img alt="Based in Dhaka (GMT+6)" src="https://img.shields.io/badge/Based%20in-Dhaka%20(GMT%2B6)-ad0f28?style=flat-square&labelColor=1a1a1a" />
  <img alt="Works in English and Bangla" src="https://img.shields.io/badge/Works%20in-English%20%C2%B7%20%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE-555?style=flat-square&labelColor=1a1a1a" />
</p>

<p align="center">Founder, <a href="https://fringebytetech.com"><b>FringeByte Technologies</b></a> · Software Engineer, National Heart Foundation Hospital &amp; Research Institute</p>

<p align="center">
  <b>Recently shipped</b><br/>
  <sub>
  <b>Dec 2026</b> · <a href="https://fringebytetech.com/services/hospital-management-software#case-study">CHTB HIMS</a>: each doctor's most-used medicines and doses as one-tap chips &nbsp;·&nbsp;
  <b>Dec 2026</b> · <a href="https://fringebytetech.com/services/ecommerce-website-development#case-study">Muslim Ummah Mart</a>: free pickup from the shop at checkout, supplier records with opening balances, work orders on the shop's own letterhead &nbsp;·&nbsp;
  <b>Dec 2026</b> · <a href="https://fringebytetech.com">FringeByte office system</a>: quotations, client ledgers and a cash book &nbsp;·&nbsp;
  <b>Dec 2026</b> · <a href="https://github.com/azizulbcse/laravel-bangla">laravel-bangla</a>, an open-source package
  </sub>
</p>

---

## Why clients work with me

| | |
|---|---|
| <img src="icons/flask-conical.svg" width="20" height="20" align="top" alt="" />&nbsp; **Tests on every project** | Each recent project has its own automated test suite (130 to 670+ tests) and a CI pipeline that runs it on every change. |
| <img src="icons/shield-check.svg" width="20" height="20" align="top" alt="" />&nbsp; **Security from the start** | Security headers, rate-limited forms that stop spam, private file storage and audit trails. In one independent review I found and closed a live leak of 13,000+ people's personal records. |
| <img src="icons/refresh-cw.svg" width="20" height="20" align="top" alt="" />&nbsp; **Moving old systems without stopping them** | I move live systems one module at a time while the old system keeps running on the same database. Schema changes only add, never remove. The last move, a savings society's records, lost nothing. |
| <img src="icons/gauge.svg" width="20" height="20" align="top" alt="" />&nbsp; **Fast pages** | My own company site scores 100 / 100 / 100 / 100 on Google PageSpeed for mobile (Dec 2026). |
| <img src="icons/book-open.svg" width="20" height="20" align="top" alt="" />&nbsp; **Easy to hand over** | Bangla user manuals inside the app, guides for each role, checked backups and clean deploys. Your team can run the system without calling me. |
| <img src="icons/handshake.svg" width="20" height="20" align="top" alt="" />&nbsp; **I stay** | I have been the core developer of a 42-module hospital system since 2014, and I still run and improve it. |

---

## Main work

### <img src="icons/hospital.svg" width="24" height="24" align="top" alt="" /> National Heart Foundation Hospital: 42-module HMS, desktop to web
[Case Study](https://github.com/azizulbcse/nhfri-hims-case-study) · *Internal system*

- **Problem:** a 42-module desktop hospital system (C# .NET, Oracle) running two hospital branches had to move to the web, and the hospital could not stop for even a day.
- **How:** a rebuild on **ASP.NET Core + React/Next.js**, one module at a time, on the same live database. Schema changes only add, and tables still shared with the old system use lock-and-retry.
- **Done so far:** a staff portal with live OPD, IPD, CAG and CABG dashboards, appointments and consultants with SMS alerts, a public notice board, and a helpdesk where anyone can check a ticket by QR.

### <img src="icons/heart-pulse.svg" width="24" height="24" align="top" alt="" /> CHTB HIMS: hospital system for a children's heart hospital
[Case Study](https://fringebytetech.com/services/hospital-management-software#case-study) · *Private deployment*

<img src="chtb-hims-dashboard.jpg" alt="CHTB HIMS admin dashboard" width="720" />

- **Problem:** Child Heart Trust Bangladesh needed OPD registration, prescriptions, test billing and income reports in one system they could rely on.
- **How:** an e-prescription screen with a **20,000+ item medicine list** that learns each doctor's own habits, turning their most-used drug-and-dose combos into one-tap chips, test billing that splits revenue between doctor and lab, patient cards and prescriptions anyone can verify by QR, and counter printing without print dialogs.
- **Result:** reports and audit logs in one place, a PostgreSQL test suite running in GitHub Actions, a locked-down VPS and a full Bangla user manual.

### <img src="icons/shopping-cart.svg" width="24" height="24" align="top" alt="" /> Muslim Ummah Mart: online store with a bilingual admin
[Live](https://muslimummahmart.com) · [Case Study](https://fringebytetech.com/services/ecommerce-website-development#case-study) · *Live since November 2026*

<a href="https://muslimummahmart.com"><img src="muslim-ummah-mart.jpg" alt="Muslim Ummah Mart online store on desktop and mobile" width="720" /></a>

- **Problem:** a halal honey, ghee and spice brand wanted its own online store, in English and Bangla, that its team could run without a developer.
- **How:** **Laravel 13 · PostgreSQL 16 · Filament 5.** The store installs like an app. Customers order through checkout, a **one-tap Buy now** or WhatsApp and pay cash on delivery or by **Bangla QR**, with home delivery or **free pickup from the shop**. Product photos of any shape become **square copies without cropping**, offer cards show the **live discount and days left**, and the FAQ takes delivery charges straight from the settings. The bilingual admin runs orders, stock, expenses, investor receipts, suppliers with their **opening balances** and purchase work orders, each **checkable by QR**.
- **Result:** **670+ automated tests**, a backup page that checks each backup is intact, an encrypted (AES) off-site copy every week, and deploys that roll themselves back if a release fails.

### <img src="icons/factory.svg" width="24" height="24" align="top" alt="" /> Naogaon Accessories: buyer website and delivery-challan ERP
[Case Study](https://fringebytetech.com/services/garment-manufacturing-erp-software#case-study) · *Private deployment*

<img src="naogaon-website.jpg" alt="Naogaon Accessories corporate website, desktop in English and mobile in Bangla" width="720" />

- **Problem:** a garment-accessories maker that sells abroad needed to reach foreign buyers online and run its challans and factories from one place.
- **How:** **one Laravel 13 codebase** for both. The bilingual buyer website is edited from the ERP, buyers send RFQs with files, and every delivery challan can be checked by QR.
- **Result:** staff update the website themselves, every change is logged, **170+ automated tests** and a Bangla user manual in the app.

<details>
<summary><b>Three more case studies: a savings society, a surgeon's website and clinic system, and my own company's site</b></summary>
<br/>

### <img src="icons/piggy-bank.svg" width="24" height="24" align="top" alt="" /> Amra 11 Jon Somobay Somiti: cooperative savings system
[Live](https://amra11jon.fringebytetech.com) · [Case Study](https://fringebytetech.com/services/somiti-software#case-study) · *Live since December 2026*

<a href="https://fringebytetech.com/services/somiti-software#case-study"><img src="amra11jon-member-app.jpg" alt="Amra 11 Jon: a member's own account on a phone and the QR statement verification page (demo data)" width="720" /></a>

- **Problem:** a savings society ran on an old system only the committee could use. Members had to phone someone to find out what they had paid or still owed.
- **How:** rebuilt from scratch on **Laravel 13 · Filament 5.** Members log in with their mobile number. Deposits go from draft to posted with receipts and a warning on duplicates, SMS and email go out at once without a queue worker, statements carry a signed QR code, and the ledger fills itself from deposits, FDRs, land and expenses.
- **Result:** every record moved with **nothing lost**, **130+ automated tests**, a backup every night with 30 days kept, an installable app (PWA) and a Bangla manual that changes with the user's role.

### <img src="icons/stethoscope.svg" width="24" height="24" align="top" alt="" /> Dr. Prodip Kumar Biswas: doctor's website and prescription system
[Live](https://prodipkbiswas.com) · [Case Study](https://fringebytetech.com/services/doctor-website-e-prescription#case-study)

<a href="https://prodipkbiswas.com"><img src="prodipkbiswas-homepage.png" alt="Dr. Prodip Kumar Biswas portfolio homepage" width="720" /></a>

- **Problem:** a children's heart surgeon needed a public website that shows up in Google, plus a clinic system his front desk and assistants could use every day for appointments, patient records, prescriptions and billing. All of it on ordinary shared hosting with no SSH.
- **How:** **Laravel 13 · PHP 8.5 · MySQL.** A prescription screen with QR verification and a dose calculator by child's weight, patient, visit and billing screens by role, English and Bangla pages on 20+ operations and conditions for search, and a cron-based deploy that runs the tests first and rolls back if something breaks.
- **Result:** **500+ automated tests**, nightly database backups in a password-protected admin, HTTPS forced with HSTS, and deploys that fix themselves if one fails, with no downtime.

### <img src="icons/building-2.svg" width="24" height="24" align="top" alt="" /> FringeByte Technologies: company website and private office system
[Live](https://fringebytetech.com) · *My own company · the office system is private*

<a href="https://fringebytetech.com"><img src="fringebytetech-website.jpg" alt="FringeByte Technologies website, English on desktop and Bangla on mobile" width="720" /></a>

- **Problem:** a software company has to show it can do what it sells. That means a website that ranks in two languages and a back office that runs the business without spreadsheets.
- **How:** **Laravel 13 · PHP 8.5 · Tailwind · Alpine.** English and Bangla pages with hreflang and structured data, a blog with an Atom feed, `security.txt` and `llms.txt`. Behind it, an office system that takes each enquiry through quotation, project, invoice and a money receipt checkable by QR, with client ledgers, a cash book, profit and loss, and visitor counts without cookies.
- **Result:** Google PageSpeed **100 / 100 / 100 / 100** on mobile (Dec 2026), **390+ automated tests**, a CI pipeline that tests and publishes every release, nightly database backups, and a full security review. Anything destructive asks for the password again.

</details>

---

## Latest from the blog

<!-- BLOG-POST-LIST:START -->
- [Starting an Online Store in Bangladesh: What Your E-commerce Website Really Needs](https://fringebytetech.com/blog/ecommerce-website-bangladesh-guide) · <sub>09 Dec 2026</sub>
- [Moving Your Somiti’s Accounts to Software: What to Know Before You Switch](https://fringebytetech.com/blog/somiti-software-before-you-switch) · <sub>09 Dec 2026</sub>
- [What Happens When Your Domain or Hosting Expires, and How to Make Sure It Never Does](https://fringebytetech.com/blog/domain-hosting-expiry-what-happens) · <sub>09 Dec 2026</sub>
- [How much does custom software cost in Bangladesh? 6 things that decide the price](https://fringebytetech.com/blog/custom-software-cost-bangladesh) · <sub>08 Dec 2026</sub>
<!-- BLOG-POST-LIST:END -->

<sub>Updated automatically every week from <a href="https://fringebytetech.com/blog">fringebytetech.com/blog</a>.</sub>

---

## Open source

### <img src="icons/package.svg" width="24" height="24" align="top" alt="" /> [laravel-bangla](https://github.com/azizulbcse/laravel-bangla): Bangla for PHP and Laravel
[![Tests](https://github.com/azizulbcse/laravel-bangla/actions/workflows/tests.yml/badge.svg)](https://github.com/azizulbcse/laravel-bangla/actions/workflows/tests.yml) [![Packagist](https://img.shields.io/packagist/v/fringebyte/laravel-bangla.svg?label=packagist)](https://packagist.org/packages/fringebyte/laravel-bangla)

Every Bangladeshi app ends up writing these helpers again, so I took them out of my production systems: Taka in lakh and crore (`৳ ১৯,৬৪,০০০`), amounts in words for receipts and vouchers (*আট লক্ষ এক হাজার … টাকা মাত্র*), Bangla digits and dates, and Bangladeshi mobile numbers cleaned up from any format, with the operator detected. For Laravel there are Blade directives and a `bd_mobile` validation rule. **No dependencies, 100+ tests, PHPStan at max level**, CI on PHP 8.2 to 8.5.

```bash
composer require fringebyte/laravel-bangla
```

---

## More projects

| Project | Industry | What I built | Links |
|---|---|---|---|
| **NHCSBD MIMS** | Microfinance | Member finance ERP: deposits, EMI loans, income shared out by phase, treasury, statements checkable by QR | [Live](https://nhcsbd.org) · [Case Study](https://fringebytetech.com/services/erp-software#case-study) |
| **BACTA** | Medical association | National surgery statistics registry, member sign-up workflow, journal archive that checks the contents of uploaded ZIPs, and private documents for members only (Laravel 13) | [Live](https://bactabd.org) · [Case Study](https://fringebytetech.com/services/website-development#case-study) |
| **Tawwab Trade Center** | Trading | Stock, sales, dues and accounts with SMS receipts, in place of paper registers (live since Sep 2024) | [Case Study](https://fringebytetech.com/services/inventory-accounting-software#case-study) |
| **Karpas Bangla International** | Textile &amp; jute export | Export sourcing website. First built in 2022, rebuilt on Laravel 13 and relaunched in Nov 2026 with a working enquiry form, SEO and tighter security | [Live](https://karpas.com.bd) |
| **Prime Global Manufacturing** | Apparel sourcing | Company portal for a sourcing business in Bangladesh and Hong Kong | [Live](https://primeglobalmfg.com) |
| **Glory IT Solutions** | IT services | Business website for a DevOps and cloud consultancy | [Live](https://gloryitsolutions.com) · [Repo](https://github.com/azizulbcse/gloryitsolutions) |

<details>
<summary><b>Earlier projects</b></summary>
<br/>

| Project | Industry | What I built | Links |
|---|---|---|---|
| **Tobacco Free Bangladesh Platform** | Public health | Awareness website for tobacco control in Bangladesh (2023) | No longer online |
| **Haven City Housing Ltd.** | Real estate | Company website, plus a property, booking and client management system (built through a partner agency). I maintain both today | [Live](https://hchousingltd.com) · *System is private* |
| **Inventory &amp; Stock Management** | Supply chain | Stock value across warehouses, reorder alerts, purchase and sales analytics | *Private deployment* |
| **University of Dhaka: Electric Billing** | Education | Power usage tracking with custom tariffs and billing for many departments (C# .NET) | Still in use |
| **NITOR: Nursing &amp; Hospital Software** | Healthcare | Nurse scheduling, later grown into a full hospital management system (C# .NET) | Still in use |
| **Pharmacy &amp; Canteen Management** | Institutions | Stock and sales tracking for an institution's pharmacy and canteen (C# .NET) | Still in use |

</details>

<details>
<summary><b>More screenshots</b></summary>
<br/>

**CHTB HIMS: OPD tickets with revenue split**<br/>
<img src="chtb-hims-opd-tickets.jpg" alt="CHTB HIMS OPD ticket directory with revenue split and filters" width="720" />

**CHTB HIMS: today's patient queue**<br/>
<img src="chtb-hims-patient-queue.jpg" alt="CHTB HIMS today's patient queue, connected live to reception" width="720" />

**CHTB HIMS: test orders and revenue share**<br/>
<img src="chtb-hims-test-orders.jpg" alt="CHTB HIMS test orders list with doctor/lab revenue share" width="720" />

**CHTB HIMS: income from every source**<br/>
<img src="chtb-hims-income-report.jpg" alt="CHTB HIMS income report across OPD, test and PVC card revenue" width="720" />

**CHTB HIMS: activity log that shows any tampering**<br/>
<img src="chtb-hims-activity-log.jpg" alt="CHTB HIMS activity log with chain-integrity verification" width="720" />

**Karpas Bangla International, relaunched Nov 2026**<br/>
<a href="https://karpas.com.bd"><img src="karpas-website.jpg" alt="Karpas Bangla International website homepage" width="720" /></a>

**Naogaon ERP: website content edited from the back office**<br/>
<img src="naogaon-erp.jpg" alt="Naogaon ERP back office editing the website content, and the public challan verification page" width="720" />

**Tawwab Trade Center: sales entry**<br/>
<img src="ttc-sales-entry.png" alt="Tawwab Trade Center sales entry screen" width="720" />

</details>

---

## Tech stack

| | |
|---|---|
| **Backend** | <img src="icons/php.svg" width="20" height="20" align="top" alt="" /> PHP &nbsp;&nbsp; <img src="icons/laravel.svg" width="20" height="20" align="top" alt="" /> Laravel &nbsp;&nbsp; <img src="icons/csharp.svg" width="20" height="20" align="top" alt="" /> C# &nbsp;&nbsp; <img src="icons/dotnetcore.svg" width="20" height="20" align="top" alt="" /> ASP.NET Core |
| **Frontend** | <img src="icons/react.svg" width="20" height="20" align="top" alt="" /> React &nbsp;&nbsp; <img src="icons/nextjs.svg" width="20" height="20" align="top" alt="" /> Next.js &nbsp;&nbsp; <img src="icons/javascript.svg" width="20" height="20" align="top" alt="" /> JavaScript &nbsp;&nbsp; <img src="icons/tailwindcss.svg" width="20" height="20" align="top" alt="" /> Tailwind CSS |
| **Database** | <img src="icons/postgresql.svg" width="20" height="20" align="top" alt="" /> PostgreSQL &nbsp;&nbsp; <img src="icons/mysql.svg" width="20" height="20" align="top" alt="" /> MySQL &nbsp;&nbsp; <img src="icons/oracle.svg" width="20" height="20" align="top" alt="" /> Oracle &nbsp;&nbsp; <img src="icons/microsoftsqlserver.svg" width="20" height="20" align="top" alt="" /> SQL Server |
| **Admin and CI** | Filament &nbsp;&nbsp; <img src="icons/githubactions.svg" width="20" height="20" align="top" alt="" /> GitHub Actions |

---

## How I work

```text
Understand the business → Design the system and database → Build it, with tests
        → Deploy and hand over (manuals, backups) → Support and improve
```

**Industries:** Healthcare &amp; HIMS · Finance, microfinance &amp; cooperatives · ERP &amp; accounting · Garments &amp; manufacturing · Inventory &amp; supply chain · Institutions &amp; NGOs · Research &amp; M&amp;E (KoBoToolbox field data) · E-commerce

**Ways to work together:** new systems (ERP, HIMS, online stores, websites) · moving old systems to the web · ongoing maintenance and support.

<p align="center"><sub>Most of my production code is in private client repositories, so the links above go to live systems and case studies. Many more websites were built white-label for other agencies and are not listed.</sub></p>

---

## Get in touch

Have a system to build, or an old one to move to the web? Send me a few lines about what you need.

- **WhatsApp:** [+880 1728-226580](https://wa.me/8801728226580)
- **Email:** [azizulbcse@gmail.com](mailto:azizulbcse@gmail.com)
- **LinkedIn:** [Md. Azizul Haque Sohel](https://www.linkedin.com/in/azizulhaquesohel/)
- **Company:** [FringeByte Technologies](https://fringebytetech.com) · [Services and case studies](https://fringebytetech.com/services) · [Portfolio](https://fringebytetech.com/portfolio)
