# فحص الاستعادة والأداء المحلي | Local recovery and timing checks

من مجلد المنظمة الذي يحتوي على هذا الدليل، استخدم Python 3.11 أو أحدث وملفات PostgreSQL 18.7 التنفيذية وحزمة ‎.NET 11. ابنِ مشروعَي API وDbMigrator في وضع Release أولًا. عدّل مسارات المصدر ومجلد PostgreSQL في الأمثلة أدناه. على لينكس شغّل الفحص بحساب عادي.

Run from the directory containing the tools folder. Use Python 3.11+, PostgreSQL 18.7 binaries and .NET 11. Build the API and DbMigrator in Release first. Adjust the repository and PostgreSQL paths. Run as a non-root user on Linux. The paths below assume sibling checkouts.

~~~sh
dotnet build ../ghaylstack/src/GhaylStack.slnx -c Release
dotnet build ../ghayl-fleet/src/GhaylFleet.slnx -c Release
dotnet build ../ghayl-ai/src/Host/GhaylAI.Api/GhaylAI.Api.csproj -c Release
dotnet build ../ghayl-ai/src/Host/GhaylAI.DbMigrator/GhaylAI.DbMigrator.csproj -c Release
python -m unittest discover -s tools -p test_recovery.py
python tools/recovery.py stack --repo ../ghaylstack --pg-bin /path/to/postgresql/bin
python tools/recovery.py fleet --repo ../ghayl-fleet --pg-bin /path/to/postgresql/bin
python tools/recovery.py ai --repo ../ghayl-ai --pg-bin /path/to/postgresql/bin
~~~

تعمل الأداة محليًا بقاعدة مؤقتة وبيانات مصطنعة. بعد تسجيل الدخول تنشئ تذكرة أو مركبة أو مستندًا، وتقرأ السجل نفسه بالتوازي. توقف الخادم وقاعدة البيانات قبل النسخ، وتقارن بصمات الملفات، ثم تعيد تشغيل النسخة وتطبق الترحيلات وتتحقق من رفض القراءة المجهولة ومن عودة السجل بعد تسجيل الدخول. تحذف البيانات المؤقتة في النهاية. لا تستخدم هذا الفحص لنسخ بيانات الإنتاج.

The tool accepts no live endpoint or existing connection string. It uses a fresh private cluster on loopback, synthetic credentials, one record and a temporary directory. It stops the API and PostgreSQL before making a cold copy, verifies file hashes, boots the copy, reapplies the same migrations, checks for HTTP 401 anonymously and verifies the record after login. It does not test cross-version migration, object storage, production backups, model generation or many independent users.

Defaults are 100 authenticated reads with eight concurrent workers, alternating Arabic and English headers. Each request uses a fresh HTTP connection. Processing ends on any error. Adjust with --workers 1..16 and --requests up to 180. Optional --max-p95-ms sets a local regression threshold in milliseconds. A nonzero exit indicates failure. Reported recovery seconds include copying, verification, database startup, migrations, API startup and the read check. Compare runs only under similar conditions.

المدة p95 هي زمن إتمام 95% من القراءات أو أقل. تحدد --max-p95-ms حدًا اختياريًا للفشل. لا تقيس العينة سعة الإنتاج أو عدد المستخدمين المستقلين. لا يشمل الفحص تخزين المرفقات أو الترقية بين إصدارات مختلفة أو توليد إجابات النماذج.

## Logical restore in Docker | الاستعادة المنطقية باستخدام Docker

Build the Release API and migrator as above. With a local Docker context on Linux or Docker Desktop, prepare the pinned PostgreSQL 18.7 image once. The checker refuses a remote context or a DOCKER_HOST override. No credentials, volume names, URLs or connection strings are accepted as arguments.

ابنِ واجهة الخدمة وأداة الترحيل بوضع الإصدار كما سبق. جهّز صورة PostgreSQL 18.7 المحددة أدناه مرة واحدة على Docker المحلي. ترفض الأداة خادمًا بعيدًا أو ضبط DOCKER_HOST، ولا تطلب بيانات دخول أو أسماء وحدات تخزين أو عناوين خوادم أو سلاسل اتصال.

~~~sh
docker pull postgres@sha256:160c9d77c84f677c94b26bd4756374f9e5a482a2d225b727776e4d8ad864bf58
python -m unittest discover -s tools
python tools/restore_docker.py stack --repo ../ghaylstack
python tools/restore_docker.py ai --repo ../ghayl-ai
python tools/restore_docker.py fleet --repo ../ghayl-fleet
~~~

Each run seeds a new database, creates a synthetic record through the API and reads it in English. The tool stops that API, captures a custom-format pg_dump in memory and stops its disposable database. It restores into a second clean container with a different password, reapplies migrations and requires both an anonymous HTTP 401 and an authenticated Arabic read of the original marker. Each temporary container uses memory-backed storage and a randomly assigned loopback port. Docker removes it on stop. Use a trusted local test machine with sufficient free memory. A forced interruption can leave a check container running. The label `ghayl.check=logical-restore` identifies these instances.

تبدأ كل جولة بقاعدة بيانات جديدة وسجل تجريبي يُنشأ عبر واجهة الخدمة وتُراجع قيمته بالإنجليزية. تُحفظ نسخة pg_dump في الذاكرة ويُوقف الخادم الأول. تستعيد الأداة النسخة داخل حاوية مؤقتة أخرى بكلمة مرور مختلفة، وتعيد تطبيق الترحيلات، وتتحقّق من رفض الوصول دون تسجيل الدخول برمز HTTP 401 ثم من تطابق السجل عند قراءته بالعربية بعد تسجيل الدخول. تستخدم الحاويات ذاكرة مؤقتة ومنفذًا محليًا عشوائيًا وتُحذف بعد توقفها. استخدم جهاز اختبار موثوقًا بذاكرة كافية. قد يؤدي الإيقاف القسري إلى بقاء حاوية قيد التشغيل، ويمكن تمييزها بالوسم أعلاه.

This covers one database record per product on the same host. It excludes external object storage, model inference, production backups, cross-version upgrades, independent hosts and performance qualification. The separate native PostgreSQL tool above retains the cold-copy and timing tests.

يغطي الفحص سجلًا واحدًا لكل منتج على الجهاز نفسه. لا يشمل تخزين الملفات الخارجي أو توليد الإجابات أو نسخ الإنتاج أو الترقية بين الإصدارات أو الاستعادة على جهاز مستقل أو قياس قدرة النظام. تبقى اختبارات النسخ البارد والتوقيت في الأداة السابقة.

## Profile checks | فحص صفحة المنظمة

The [GitHub organization profile guide](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile) distinguishes public navigation from members-only content. Keep the public README focused on publicly accessible projects. Test both language variants with `python -m unittest discover -s tools -p test_profile.py`. Check the guide library on the website before publishing its profile link.

يفصل دليل GitHub بين العرض العام ومحتوى الأعضاء. حافظ على روابط المنتجات المتاحة للعموم في الملف العام واختبر تطابق اللغتين. تحقّق من إتاحة مكتبة الأدلة في الموقع قبل نشر رابطها في صفحة المنظمة.

With Python Playwright and Chromium installed, run `python tools/check_demos.py` against the public website or set `GHAYL_SITE_ORIGIN` to a combined loopback preview. Set `GHAYL_BROWSER_CHANNEL=chrome` to use installed Chrome. Each isolated browser context creates and filters a simulated ticket, opens a citation by keyboard and checks a 50 km return at 80 baisa per kilometre.

بعد تثبيت Playwright وChromium، شغّل `python tools/check_demos.py` للموقع العام أو حدّد خادم المعاينة المحلي في `GHAYL_SITE_ORIGIN`. يتحقق كل اختبار من إنشاء تذكرة تجريبية وتصفيتها وفتح استشهاد بلوحة المفاتيح وتكلفة رحلة عودة طولها ٥٠ كم بسعر ٨٠ بيسة للكيلومتر.
