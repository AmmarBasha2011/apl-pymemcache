Last updated: 2026-12-02

# مكتبة pymemcache للغة APL

عميل ميمكاش. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymemcache`.

## التثبيت

```
عمار مكتبة تحميل pymemcache
```

أو من داخل مشروعك:

```apl
استورد pymemcache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymemcache`، فلازم تكون متسطبة:

```
pip install pymemcache
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 123، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_ميم_كاش_بول_وبجيكت_بول` | `pymemcache.pool.ObjectPool` | دالة |
| `بي_ميم_كاش_بول_وبجيكت_بول_امسح` | `pymemcache.pool.ObjectPool.clear` | دالة |
| `بي_ميم_كاش_بول_وبجيكت_بول_جلب` | `pymemcache.pool.ObjectPool.get` | دالة |
| `بي_ميم_كاش_بول_وبجيكت_بول_جلب_اند_ريليس` | `pymemcache.pool.ObjectPool.get_and_release` | دالة |
| `بي_ميم_كاش_بول_وبجيكت_بول_ديستروي` | `pymemcache.pool.ObjectPool.destroy` | دالة |
| `بي_ميم_كاش_بول_وبجيكت_بول_ريليس` | `pymemcache.pool.ObjectPool.release` | دالة |
| `بي_ميم_كاش_سيرد_بيثون_ميمكاتش_ديسيرياليزير` | `pymemcache.serde.python_memcache_deserializer` | دالة |
| `بي_ميم_كاش_سيرد_بيكل_سيرد` | `pymemcache.serde.PickleSerde` | دالة |
| `بي_ميم_كاش_سيرد_بيكل_سيرد_ديسيرياليز` | `pymemcache.serde.PickleSerde.deserialize` | دالة |
| `بي_ميم_كاش_سيرد_بيكل_سيرد_سيرياليز` | `pymemcache.serde.PickleSerde.serialize` | دالة |
| `بي_ميم_كاش_سيرد_جلب_بيثون_ميمكاتش_سيرياليزير` | `pymemcache.serde.get_python_memcache_serializer` | دالة |
| `بي_ميم_كاش_سيرد_كومبريسيد_سيرد` | `pymemcache.serde.CompressedSerde` | دالة |
| `بي_ميم_كاش_سيرد_كومبريسيد_سيرد_ديسيرياليز` | `pymemcache.serde.CompressedSerde.deserialize` | دالة |
| `بي_ميم_كاش_سيرد_كومبريسيد_سيرد_سيرياليز` | `pymemcache.serde.CompressedSerde.serialize` | دالة |
| `بي_ميم_كاش_سيرد_ليجاسي_ورابينج_سيرد` | `pymemcache.serde.LegacyWrappingSerde` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت` | `pymemcache.fallback.FallbackClient` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_أضف` | `pymemcache.fallback.FallbackClient.add` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_أغلق` | `pymemcache.fallback.FallbackClient.close` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_ألحق` | `pymemcache.fallback.FallbackClient.append` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_إحصاءات` | `pymemcache.fallback.FallbackClient.stats` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_احذف` | `pymemcache.fallback.FallbackClient.delete` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_بريبيند` | `pymemcache.fallback.FallbackClient.prepend` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_تاوتش` | `pymemcache.fallback.FallbackClient.touch` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_جلب` | `pymemcache.fallback.FallbackClient.get` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_جلب_كثير` | `pymemcache.fallback.FallbackClient.get_many` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_جيتس` | `pymemcache.fallback.FallbackClient.gets` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_جيتس_كثير` | `pymemcache.fallback.FallbackClient.gets_many` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_ديكر` | `pymemcache.fallback.FallbackClient.decr` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_ريبلاك` | `pymemcache.fallback.FallbackClient.replace` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_ضبط` | `pymemcache.fallback.FallbackClient.set` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_فلوش_كل` | `pymemcache.fallback.FallbackClient.flush_all` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_كاس` | `pymemcache.fallback.FallbackClient.cas` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_كويت` | `pymemcache.fallback.FallbackClient.quit` | دالة |
| `بي_ميم_كاش_فالباك_فالباك_كلينت_ينكر` | `pymemcache.fallback.FallbackClient.incr` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت` | `pymemcache.client.base.PooledClient` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_أضف` | `pymemcache.client.base.PooledClient.add` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_أغلق` | `pymemcache.client.base.PooledClient.close` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ألحق` | `pymemcache.client.base.PooledClient.append` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_إحصاءات` | `pymemcache.client.base.PooledClient.stats` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_احذف` | `pymemcache.client.base.PooledClient.delete` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_احذف_كثير` | `pymemcache.client.base.PooledClient.delete_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_بريبيند` | `pymemcache.client.base.PooledClient.prepend` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_تاوتش` | `pymemcache.client.base.PooledClient.touch` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_تشيك_مفتاح` | `pymemcache.client.base.PooledClient.check_key` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جلب` | `pymemcache.client.base.PooledClient.get` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جلب_كثير` | `pymemcache.client.base.PooledClient.get_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جيتس` | `pymemcache.client.base.PooledClient.gets` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جيتس_كثير` | `pymemcache.client.base.PooledClient.gets_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ديكر` | `pymemcache.client.base.PooledClient.decr` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_راو_كوماند` | `pymemcache.client.base.PooledClient.raw_command` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ريبلاك` | `pymemcache.client.base.PooledClient.replace` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_شوتدون` | `pymemcache.client.base.PooledClient.shutdown` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ضبط` | `pymemcache.client.base.PooledClient.set` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ضبط_كثير` | `pymemcache.client.base.PooledClient.set_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_فلوش_كل` | `pymemcache.client.base.PooledClient.flush_all` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_فيرسيون` | `pymemcache.client.base.PooledClient.version` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_كاس` | `pymemcache.client.base.PooledClient.cas` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_كويت` | `pymemcache.client.base.PooledClient.quit` | دالة |
| `بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ينكر` | `pymemcache.client.base.PooledClient.incr` | دالة |
| `بي_ميم_كاش_كلينت_أساس_تشيك_مفتاح_هيلبير` | `pymemcache.client.base.check_key_helper` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت` | `pymemcache.client.base.Client` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_أضف` | `pymemcache.client.base.Client.add` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_أغلق` | `pymemcache.client.base.Client.close` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ألحق` | `pymemcache.client.base.Client.append` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_إحصاءات` | `pymemcache.client.base.Client.stats` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_احذف` | `pymemcache.client.base.Client.delete` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_احذف_كثير` | `pymemcache.client.base.Client.delete_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_بريبيند` | `pymemcache.client.base.Client.prepend` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_تاوتش` | `pymemcache.client.base.Client.touch` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_تشيك_مفتاح` | `pymemcache.client.base.Client.check_key` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_جلب` | `pymemcache.client.base.Client.get` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_جلب_كثير` | `pymemcache.client.base.Client.get_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_جيتس` | `pymemcache.client.base.Client.gets` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_جيتس_كثير` | `pymemcache.client.base.Client.gets_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ديكر` | `pymemcache.client.base.Client.decr` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ذاكرة_مؤقتة_ميمليميت` | `pymemcache.client.base.Client.cache_memlimit` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_راو_كوماند` | `pymemcache.client.base.Client.raw_command` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ريبلاك` | `pymemcache.client.base.Client.replace` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_شوتدون` | `pymemcache.client.base.Client.shutdown` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ضبط` | `pymemcache.client.base.Client.set` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ضبط_كثير` | `pymemcache.client.base.Client.set_many` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_فلوش_كل` | `pymemcache.client.base.Client.flush_all` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_فيرسيون` | `pymemcache.client.base.Client.version` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_كاس` | `pymemcache.client.base.Client.cas` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_كويت` | `pymemcache.client.base.Client.quit` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كلينت_ينكر` | `pymemcache.client.base.Client.incr` | دالة |
| `بي_ميم_كاش_كلينت_أساس_كيباليف_وبتس` | `pymemcache.client.base.KeepaliveOpts` | دالة |
| `بي_ميم_كاش_كلينت_أساس_نورماليز_سيرفير_سبيك` | `pymemcache.client.base.normalize_server_spec` | دالة |
| `بي_ميم_كاش_كلينت_ريترينج_ريترينج_كلينت` | `pymemcache.client.retrying.RetryingClient` | دالة |
| `بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش` | `pymemcache.client.rendezvous.RendezvousHash` | دالة |
| `بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_أضف_نود` | `pymemcache.client.rendezvous.RendezvousHash.add_node` | دالة |
| `بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_احذف_نود` | `pymemcache.client.rendezvous.RendezvousHash.remove_node` | دالة |
| `بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_جلب_نود` | `pymemcache.client.rendezvous.RendezvousHash.get_node` | دالة |
| `بي_ميم_كاش_كلينت_مورمور_3_مورمور_3_32` | `pymemcache.client.murmur3.murmur3_32` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت` | `pymemcache.client.hash.HashClient` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أضف` | `pymemcache.client.hash.HashClient.add` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أضف_سيرفير` | `pymemcache.client.hash.HashClient.add_server` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أغلق` | `pymemcache.client.hash.HashClient.close` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ألحق` | `pymemcache.client.hash.HashClient.append` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف` | `pymemcache.client.hash.HashClient.delete` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف_سيرفير` | `pymemcache.client.hash.HashClient.remove_server` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف_كثير` | `pymemcache.client.hash.HashClient.delete_many` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_بريبيند` | `pymemcache.client.hash.HashClient.prepend` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_تاوتش` | `pymemcache.client.hash.HashClient.touch` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جلب` | `pymemcache.client.hash.HashClient.get` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جلب_كثير` | `pymemcache.client.hash.HashClient.get_many` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جيتس` | `pymemcache.client.hash.HashClient.gets` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جيتس_كثير` | `pymemcache.client.hash.HashClient.gets_many` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ديكر` | `pymemcache.client.hash.HashClient.decr` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ريبلاك` | `pymemcache.client.hash.HashClient.replace` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ضبط` | `pymemcache.client.hash.HashClient.set` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ضبط_كثير` | `pymemcache.client.hash.HashClient.set_many` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_فلوش_كل` | `pymemcache.client.hash.HashClient.flush_all` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_كاس` | `pymemcache.client.hash.HashClient.cas` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_كويت` | `pymemcache.client.hash.HashClient.quit` | دالة |
| `بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ينكر` | `pymemcache.client.hash.HashClient.incr` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_خطأ` | `pymemcache.exceptions.MemcacheError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_سيرفير_خطأ` | `pymemcache.exceptions.MemcacheServerError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_كلينت_خطأ` | `pymemcache.exceptions.MemcacheClientError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونكنون_خطأ` | `pymemcache.exceptions.MemcacheUnknownError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونكنون_كوماند_خطأ` | `pymemcache.exceptions.MemcacheUnknownCommandError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونيكسبيكتيد_أغلق_خطأ` | `pymemcache.exceptions.MemcacheUnexpectedCloseError` | دالة |
| `بي_ميم_كاش_يكسيبتيونس_ميمكاتش_يليجال_ينبوت_خطأ` | `pymemcache.exceptions.MemcacheIllegalInputError` | دالة |
| `بي_ميم_كاش_سيرد_FLAG_BYTES` | `pymemcache.serde.FLAG_BYTES` | ثابت |
| `بي_ميم_كاش_سيرد_FLAG_LONG` | `pymemcache.serde.FLAG_LONG` | ثابت |
| `بي_ميم_كاش_سيرد_FLAG_TEXT` | `pymemcache.serde.FLAG_TEXT` | ثابت |
| `بي_ميم_كاش_سيرد_FLAG_بيكل` | `pymemcache.serde.FLAG_PICKLE` | ثابت |
| `بي_ميم_كاش_سيرد_FLAG_كومبريسيد` | `pymemcache.serde.FLAG_COMPRESSED` | ثابت |
| `بي_ميم_كاش_سيرد_FLAG_ينتيجير` | `pymemcache.serde.FLAG_INTEGER` | ثابت |
| `بي_ميم_كاش_سيرد_افتراضي_بيكل_فيرسيون` | `pymemcache.serde.DEFAULT_PICKLE_VERSION` | ثابت |
| `بي_ميم_كاش_كلينت_أساس_RECV_SIZE` | `pymemcache.client.base.RECV_SIZE` | ثابت |
