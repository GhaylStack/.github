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
