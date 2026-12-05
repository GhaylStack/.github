<p align="center"><a href="https://ghaylstack.github.io/?lang=ar"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/wadi-ar.jpg?v=brand103" alt="غَيْل · مفتوح المصدر · مصمّم للمؤسسات · .NET 11 · PostgreSQL 18.7"></a></p>

<p align="center">غَيْل منصة مفتوحة المصدر لبناء تطبيقات المؤسسات بالعربية والإنجليزية. خصّص شعار كل مؤسسة وألوانها، وحدّد صلاحيات الأقسام، ونظّم الموافقات، وتابع التذاكر ومواعيد إنجازها.</p>

<p align="center"><a href="https://ghaylstack.github.io/?lang=ar#quick"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-start-ar.png" alt="التشغيل المحلي"></a> &nbsp; <a href="https://ghaylstack.github.io/?lang=ar#docs"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-guide-ar.png" alt="دليل المطوّر"></a> &nbsp; <a href="https://ghaylstack.github.io/?lang=ar#createProject"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-stack-ar.png" alt="أنشئ مشروعك"></a></p>

<p align="center"><a href="https://github.com/GhaylStack/.github/blob/main/profile/README.md">English</a> · <a href="https://ghaylstack.github.io/?lang=ar">الموقع الرسمي</a> · <a href="https://ghaylstack.github.io/?lang=ar#story">جولة في غَيْل</a> · <a href="https://github.com/GhaylStack/ghaylstack">مستودع المشروع</a> · <a href="https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2">الإصدار 1.0.2 · الهاتف تجريبي</a> · <a href="https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2">حزم الإصدار</a></p>

### [أنشئ مشروعك بأمر g — التثبيت من NuGet](https://www.nuget.org/packages/GhaylStack.CLI/1.0.2)

```powershell
dotnet tool install --global GhaylStack.CLI --version 1.0.2
g new MyCompany
cd MyCompany
.\run-local.cmd
```

[أداة غَيْل على NuGet](https://www.nuget.org/packages/GhaylStack.CLI/1.0.2) · [القالب على NuGet](https://www.nuget.org/packages/GhaylStack.NET.StarterKit/1.0.2) · [حزم GitHub للتثبيت اليدوي](https://ghaylstack.github.io/downloads/)

## حالة الإصدار والتشغيل

**الإصدار المستقر 1.0.2** متاح على [GitHub Releases](https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2) و**NuGet.org**، وقد نجح [التحقق من نشر الحزمتين في الفهرس العام](https://github.com/GhaylStack/ghaylstack/actions/runs/47535901964). يبدأ مشروع غَيْل على Windows بعد فحص المتطلبات بأمر واحد، ويتوفر Caddy لتشغيل HTTPS في الإنتاج.

[التشغيل السريع على Windows](https://ghaylstack.github.io/docs/ar/quickstart/) · [دليل HTTPS للإنتاج](https://ghaylstack.github.io/docs/ar/deployment/) · [حالة الإصدارات](https://ghaylstack.github.io/docs/ar/releases/)

## مساحة عمل لكل مؤسسة

يدير فريق المنصة المؤسسات من لوحة الإدارة. وفي لوحة المؤسسة، يتابع الموظفون الطلبات والتذاكر وفق صلاحياتهم.

[![مساحة عمل لكل مؤسسة](https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/dash-ar.webp)](https://ghaylstack.github.io/?lang=ar#platforms)

## من الطلب إلى تقرير الخدمة

يقدّم الموظف طلبًا، ويراجعه المسؤول أو من ينوب عنه. ويمكن لفريق الخدمة متابعة التنفيذ بتذكرة، وتصعيدها عند تجاوز المهلة، ثم مراجعة النتائج في التقارير.

<table><tr><td width="50%" valign="top"><strong>الموافقات والتفويضات</strong><br><a href="https://ghaylstack.github.io/?lang=ar#doc-13"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/workflows_definitions.webp" alt="الموافقات والتفويضات"></a></td><td width="50%" valign="top"><strong>تقارير الخدمة</strong><br><a href="https://ghaylstack.github.io/?lang=ar#doc-15"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/reports.webp" alt="تقارير الخدمة"></a></td></tr></table>

## استكشف المنصة

- **[وحدات غَيْل](https://ghaylstack.github.io/?lang=ar#units)** — تعرّف على الوحدات الثلاث عشرة، من إدارة المؤسسات والصلاحيات إلى التذاكر والتقارير.
- **[بنية النظام](https://ghaylstack.github.io/?lang=ar#architecture)** — تتصل واجهات الويب والهاتف بخادم ASP.NET Core. ينسّق Aspire تشغيل الخدمات محليًا، وتُحفظ السجلات في PostgreSQL.
- **[الويب والهاتف](https://ghaylstack.github.io/?lang=ar#platforms)** — بُنيت لوحتا الإدارة والمؤسسة باستخدام React، وتطبيق الهاتف باستخدام React Native وExpo. اختُبرت نسخة سابقة من تطبيق Android على محاكي x86_64. وفي فحوصات الإصدار، نجحت اختبارات الهاتف الـ١٣، وعمل خادم Expo، ونجح تصدير حزم Android وiOS. بقي التحقق على أجهزة فعلية ومحاكي iOS.

[تصفّح المصدر على GitHub](https://github.com/GhaylStack/ghaylstack) · [MIT](https://github.com/GhaylStack/ghaylstack/blob/main/LICENSE) · [حدود التشغيل](https://github.com/GhaylStack/ghaylstack/blob/main/KNOWN-LIMITATIONS.md)

## شارك في تطوير غَيْل

[دليل المساهمة](https://github.com/GhaylStack/ghaylstack/blob/main/CONTRIBUTING.md) · [تابع المشكلات والمقترحات](https://github.com/GhaylStack/ghaylstack/issues)
