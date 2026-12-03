![GhaylStack · غَيْل — Enterprise applications with .NET](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/header.svg)

<p align="center"><a href="#product">Product</a> · <a href="#architecture">Architecture</a> · <a href="#availability">Availability</a> · <a href="#arabic">العربية</a></p>

**GhaylStack** gives .NET teams a starting point for applications that serve multiple organizations. Model departments, route approvals and track service requests in English, Arabic and Portuguese.

![Tenant branding and English and Arabic appearance settings](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/tour.svg)

[Dark branding](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-dark.webp) · [Light branding](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-light.webp) · [English](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/dash-en.webp) · [العربية · RTL](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/dash-ar.webp)

## Product

<table>
<tr><td width="73%" valign="top"><strong>Operator console</strong><br>Review tenants, users and roles in the Arabic admin interface.</td><td width="27%" valign="top"><strong>Android</strong><br>Tickets, files and inbox.</td></tr>
<tr><td valign="top"><a href="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/operator-ar.webp"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/operator-ar.webp" alt="Arabic operator overview"></a></td><td valign="top"><a href="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android-poster.webp"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android-poster.webp" alt="Android demo workspace"></a></td></tr>
</table>

### From request to resolution

A regional office submits a service request. Organizational permissions determine who can approve it. A delegate can act while the manager is away. If a ticket passes its service deadline, the team can escalate it and review the outcome in reports.

### A workspace for each organization

Tenants can apply their own identity. The web clients support light and dark themes, and the Arabic layout reads from right to left. The gallery above uses demonstration data.

## Architecture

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
