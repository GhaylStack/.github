![GhaylStack · غَيْل — Enterprise applications with .NET](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/header.svg)

<p align="center"><a href="#product">Product</a> · <a href="#architecture">Architecture</a> · <a href="#availability">Availability</a> · <a href="#arabic">العربية</a></p>

**GhaylStack** gives .NET teams a starting point for applications that serve multiple organizations. Model departments, route approvals and track service requests in English, Arabic and Portuguese.

![Tenant branding and English and Arabic appearance settings](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/tour.svg)

[Dark branding](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-dark.webp) · [Light branding](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-light.webp) · [English](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/dash-en.webp) · [العربية · RTL](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/dash-ar.webp)

## Product

<table>
<tr><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#scope"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/scope.svg" alt="Organizations and access"><br><strong>Organizations and access</strong></a><br>Scope each role to an organizational unit.</td><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#approve"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/approve.svg" alt="Approvals and delegation"><br><strong>Approvals and delegation</strong></a><br>Keep decisions moving during an absence.</td></tr>
<tr><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#service"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/service.svg" alt="Tickets and service levels"><br><strong>Tickets and service levels</strong></a><br>Track deadlines and escalate overdue work.</td><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#reports"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/reports.svg" alt="Reports and export"><br><strong>Reports and export</strong></a><br>Review outcomes and export operational records.</td></tr>
<tr><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#identity"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/identity.svg" alt="Tenant branding"><br><strong>Tenant branding</strong></a><br>Give each workspace its own visual identity.</td><td width="50%" valign="top"><a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#locale"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/locale.svg" alt="Languages and layout"><br><strong>Languages and layout</strong></a><br>Support English, Arabic RTL and Portuguese.</td></tr>
</table>

Reuse these modules and budget for your own routing rules, integrations and testing. [Plan the work →](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md)

### Follow a service request

![Example approval and escalation timeline](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/request.svg)

In this illustrated example, a delegate approves a workspace request. The service desk opens a ticket, misses its target and resolves it after escalation. Your application defines the handoff and deadlines. The Android recording below shows the actual ticket list navigation.

<table>
<tr><td width="73%" valign="top"><strong>Operator console</strong><br>Review tenants, users and roles in the Arabic admin interface.</td><td width="27%" valign="top"><strong>Android</strong><br>Tickets, files and inbox.</td></tr>
<tr><td valign="top"><a href="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/operator-ar.webp"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/operator-ar.webp" alt="Arabic operator overview"></a></td><td valign="top"><a href="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android-poster.webp"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android-poster.webp"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android.gif" alt="Android recording · Home to Tickets and back"></picture></a></td></tr>
</table>

## Architecture

![Web and mobile clients, API, database, cache and file storage](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/architecture.svg)

The React web clients and optional mobile app share an ASP.NET Core API. The API checks tenant membership and permissions separately. Aspire coordinates local development.

| Layer | Technology |
| --- | --- |
| Web | React and TypeScript |
| Application | .NET 10 and ASP.NET Core |
| Data, cache and files | PostgreSQL, Valkey and RustFS |
| Mobile | Expo and React Native |

## Availability

The first public release is in preparation. We plan to make the starter kit free and open source. The source repository is currently private. Follow [GhaylStack on GitHub](https://github.com/GhaylStack) for updates.

<a name="arabic"></a>

## غَيْل

<p dir="rtl">غَيْل منصة عُمانية تساعد المطوّرين على بناء أنظمة المؤسسات باستخدام ‎.NET‎. توفّر أساسًا مشتركًا لإدارة المؤسسات وهويّاتها وصلاحيات وحداتها التنظيمية، وتدعم العربية والإنجليزية والبرتغالية، مع واجهة عربية من اليمين إلى اليسار.</p>

<p dir="rtl">عند بناء نظام لخدمات الموظفين مثلًا، يمكن تحديد من يملك صلاحية اعتماد الطلب، ومن ينوب عنه أثناء غيابه، ومتى تُصعّد التذكرة إذا تجاوزت المهلة المحددة. وللمشغّل واجهة لإدارة المنصة، ولكل مؤسسة مساحة عمل بهويّتها، مع تطبيق هاتف اختياري.</p>

<p dir="rtl"><strong>حالة المشروع</strong> — نُعدّ الإصدار العام الأول ليكون مجانيًا ومفتوح المصدر. مستودع الكود خاص حاليًا، ويمكن متابعة أخبار غَيْل عبر هذه الصفحة.</p>

[دليل الوحدات وتقدير جهد التطوير بالعربية](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.ar.md)
