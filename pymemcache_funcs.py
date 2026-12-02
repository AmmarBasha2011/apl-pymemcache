"""مولّد تلقائياً — مكتبة pymemcache لـ APL.

عميل ميمكاش.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymemcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMEMCACHE_FUNCS = {
    "بي_ميم_كاش_بول_وبجيكت_بول": "pymemcache.pool.ObjectPool",
    "بي_ميم_كاش_بول_وبجيكت_بول_امسح": "pymemcache.pool.ObjectPool.clear",
    "بي_ميم_كاش_بول_وبجيكت_بول_جلب": "pymemcache.pool.ObjectPool.get",
    "بي_ميم_كاش_بول_وبجيكت_بول_جلب_اند_ريليس": "pymemcache.pool.ObjectPool.get_and_release",
    "بي_ميم_كاش_بول_وبجيكت_بول_ديستروي": "pymemcache.pool.ObjectPool.destroy",
    "بي_ميم_كاش_بول_وبجيكت_بول_ريليس": "pymemcache.pool.ObjectPool.release",
    "بي_ميم_كاش_سيرد_بيثون_ميمكاتش_ديسيرياليزير": "pymemcache.serde.python_memcache_deserializer",
    "بي_ميم_كاش_سيرد_بيكل_سيرد": "pymemcache.serde.PickleSerde",
    "بي_ميم_كاش_سيرد_بيكل_سيرد_ديسيرياليز": "pymemcache.serde.PickleSerde.deserialize",
    "بي_ميم_كاش_سيرد_بيكل_سيرد_سيرياليز": "pymemcache.serde.PickleSerde.serialize",
    "بي_ميم_كاش_سيرد_جلب_بيثون_ميمكاتش_سيرياليزير": "pymemcache.serde.get_python_memcache_serializer",
    "بي_ميم_كاش_سيرد_كومبريسيد_سيرد": "pymemcache.serde.CompressedSerde",
    "بي_ميم_كاش_سيرد_كومبريسيد_سيرد_ديسيرياليز": "pymemcache.serde.CompressedSerde.deserialize",
    "بي_ميم_كاش_سيرد_كومبريسيد_سيرد_سيرياليز": "pymemcache.serde.CompressedSerde.serialize",
    "بي_ميم_كاش_سيرد_ليجاسي_ورابينج_سيرد": "pymemcache.serde.LegacyWrappingSerde",
    "بي_ميم_كاش_فالباك_فالباك_كلينت": "pymemcache.fallback.FallbackClient",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_أضف": "pymemcache.fallback.FallbackClient.add",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_أغلق": "pymemcache.fallback.FallbackClient.close",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_ألحق": "pymemcache.fallback.FallbackClient.append",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_إحصاءات": "pymemcache.fallback.FallbackClient.stats",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_احذف": "pymemcache.fallback.FallbackClient.delete",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_بريبيند": "pymemcache.fallback.FallbackClient.prepend",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_تاوتش": "pymemcache.fallback.FallbackClient.touch",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_جلب": "pymemcache.fallback.FallbackClient.get",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_جلب_كثير": "pymemcache.fallback.FallbackClient.get_many",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_جيتس": "pymemcache.fallback.FallbackClient.gets",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_جيتس_كثير": "pymemcache.fallback.FallbackClient.gets_many",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_ديكر": "pymemcache.fallback.FallbackClient.decr",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_ريبلاك": "pymemcache.fallback.FallbackClient.replace",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_ضبط": "pymemcache.fallback.FallbackClient.set",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_فلوش_كل": "pymemcache.fallback.FallbackClient.flush_all",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_كاس": "pymemcache.fallback.FallbackClient.cas",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_كويت": "pymemcache.fallback.FallbackClient.quit",
    "بي_ميم_كاش_فالباك_فالباك_كلينت_ينكر": "pymemcache.fallback.FallbackClient.incr",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت": "pymemcache.client.base.PooledClient",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_أضف": "pymemcache.client.base.PooledClient.add",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_أغلق": "pymemcache.client.base.PooledClient.close",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ألحق": "pymemcache.client.base.PooledClient.append",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_إحصاءات": "pymemcache.client.base.PooledClient.stats",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_احذف": "pymemcache.client.base.PooledClient.delete",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_احذف_كثير": "pymemcache.client.base.PooledClient.delete_many",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_بريبيند": "pymemcache.client.base.PooledClient.prepend",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_تاوتش": "pymemcache.client.base.PooledClient.touch",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_تشيك_مفتاح": "pymemcache.client.base.PooledClient.check_key",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جلب": "pymemcache.client.base.PooledClient.get",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جلب_كثير": "pymemcache.client.base.PooledClient.get_many",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جيتس": "pymemcache.client.base.PooledClient.gets",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_جيتس_كثير": "pymemcache.client.base.PooledClient.gets_many",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ديكر": "pymemcache.client.base.PooledClient.decr",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_راو_كوماند": "pymemcache.client.base.PooledClient.raw_command",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ريبلاك": "pymemcache.client.base.PooledClient.replace",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_شوتدون": "pymemcache.client.base.PooledClient.shutdown",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ضبط": "pymemcache.client.base.PooledClient.set",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ضبط_كثير": "pymemcache.client.base.PooledClient.set_many",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_فلوش_كل": "pymemcache.client.base.PooledClient.flush_all",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_فيرسيون": "pymemcache.client.base.PooledClient.version",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_كاس": "pymemcache.client.base.PooledClient.cas",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_كويت": "pymemcache.client.base.PooledClient.quit",
    "بي_ميم_كاش_كلينت_أساس_بوليد_كلينت_ينكر": "pymemcache.client.base.PooledClient.incr",
    "بي_ميم_كاش_كلينت_أساس_تشيك_مفتاح_هيلبير": "pymemcache.client.base.check_key_helper",
    "بي_ميم_كاش_كلينت_أساس_كلينت": "pymemcache.client.base.Client",
    "بي_ميم_كاش_كلينت_أساس_كلينت_أضف": "pymemcache.client.base.Client.add",
    "بي_ميم_كاش_كلينت_أساس_كلينت_أغلق": "pymemcache.client.base.Client.close",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ألحق": "pymemcache.client.base.Client.append",
    "بي_ميم_كاش_كلينت_أساس_كلينت_إحصاءات": "pymemcache.client.base.Client.stats",
    "بي_ميم_كاش_كلينت_أساس_كلينت_احذف": "pymemcache.client.base.Client.delete",
    "بي_ميم_كاش_كلينت_أساس_كلينت_احذف_كثير": "pymemcache.client.base.Client.delete_many",
    "بي_ميم_كاش_كلينت_أساس_كلينت_بريبيند": "pymemcache.client.base.Client.prepend",
    "بي_ميم_كاش_كلينت_أساس_كلينت_تاوتش": "pymemcache.client.base.Client.touch",
    "بي_ميم_كاش_كلينت_أساس_كلينت_تشيك_مفتاح": "pymemcache.client.base.Client.check_key",
    "بي_ميم_كاش_كلينت_أساس_كلينت_جلب": "pymemcache.client.base.Client.get",
    "بي_ميم_كاش_كلينت_أساس_كلينت_جلب_كثير": "pymemcache.client.base.Client.get_many",
    "بي_ميم_كاش_كلينت_أساس_كلينت_جيتس": "pymemcache.client.base.Client.gets",
    "بي_ميم_كاش_كلينت_أساس_كلينت_جيتس_كثير": "pymemcache.client.base.Client.gets_many",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ديكر": "pymemcache.client.base.Client.decr",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ذاكرة_مؤقتة_ميمليميت": "pymemcache.client.base.Client.cache_memlimit",
    "بي_ميم_كاش_كلينت_أساس_كلينت_راو_كوماند": "pymemcache.client.base.Client.raw_command",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ريبلاك": "pymemcache.client.base.Client.replace",
    "بي_ميم_كاش_كلينت_أساس_كلينت_شوتدون": "pymemcache.client.base.Client.shutdown",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ضبط": "pymemcache.client.base.Client.set",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ضبط_كثير": "pymemcache.client.base.Client.set_many",
    "بي_ميم_كاش_كلينت_أساس_كلينت_فلوش_كل": "pymemcache.client.base.Client.flush_all",
    "بي_ميم_كاش_كلينت_أساس_كلينت_فيرسيون": "pymemcache.client.base.Client.version",
    "بي_ميم_كاش_كلينت_أساس_كلينت_كاس": "pymemcache.client.base.Client.cas",
    "بي_ميم_كاش_كلينت_أساس_كلينت_كويت": "pymemcache.client.base.Client.quit",
    "بي_ميم_كاش_كلينت_أساس_كلينت_ينكر": "pymemcache.client.base.Client.incr",
    "بي_ميم_كاش_كلينت_أساس_كيباليف_وبتس": "pymemcache.client.base.KeepaliveOpts",
    "بي_ميم_كاش_كلينت_أساس_نورماليز_سيرفير_سبيك": "pymemcache.client.base.normalize_server_spec",
    "بي_ميم_كاش_كلينت_ريترينج_ريترينج_كلينت": "pymemcache.client.retrying.RetryingClient",
    "بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش": "pymemcache.client.rendezvous.RendezvousHash",
    "بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_أضف_نود": "pymemcache.client.rendezvous.RendezvousHash.add_node",
    "بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_احذف_نود": "pymemcache.client.rendezvous.RendezvousHash.remove_node",
    "بي_ميم_كاش_كلينت_رينديزفاوس_رينديزفاوس_هاش_جلب_نود": "pymemcache.client.rendezvous.RendezvousHash.get_node",
    "بي_ميم_كاش_كلينت_مورمور_3_مورمور_3_32": "pymemcache.client.murmur3.murmur3_32",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت": "pymemcache.client.hash.HashClient",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أضف": "pymemcache.client.hash.HashClient.add",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أضف_سيرفير": "pymemcache.client.hash.HashClient.add_server",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_أغلق": "pymemcache.client.hash.HashClient.close",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ألحق": "pymemcache.client.hash.HashClient.append",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف": "pymemcache.client.hash.HashClient.delete",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف_سيرفير": "pymemcache.client.hash.HashClient.remove_server",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_احذف_كثير": "pymemcache.client.hash.HashClient.delete_many",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_بريبيند": "pymemcache.client.hash.HashClient.prepend",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_تاوتش": "pymemcache.client.hash.HashClient.touch",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جلب": "pymemcache.client.hash.HashClient.get",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جلب_كثير": "pymemcache.client.hash.HashClient.get_many",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جيتس": "pymemcache.client.hash.HashClient.gets",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_جيتس_كثير": "pymemcache.client.hash.HashClient.gets_many",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ديكر": "pymemcache.client.hash.HashClient.decr",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ريبلاك": "pymemcache.client.hash.HashClient.replace",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ضبط": "pymemcache.client.hash.HashClient.set",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ضبط_كثير": "pymemcache.client.hash.HashClient.set_many",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_فلوش_كل": "pymemcache.client.hash.HashClient.flush_all",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_كاس": "pymemcache.client.hash.HashClient.cas",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_كويت": "pymemcache.client.hash.HashClient.quit",
    "بي_ميم_كاش_كلينت_هاش_هاش_كلينت_ينكر": "pymemcache.client.hash.HashClient.incr",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_خطأ": "pymemcache.exceptions.MemcacheError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_سيرفير_خطأ": "pymemcache.exceptions.MemcacheServerError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_كلينت_خطأ": "pymemcache.exceptions.MemcacheClientError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونكنون_خطأ": "pymemcache.exceptions.MemcacheUnknownError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونكنون_كوماند_خطأ": "pymemcache.exceptions.MemcacheUnknownCommandError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_ونيكسبيكتيد_أغلق_خطأ": "pymemcache.exceptions.MemcacheUnexpectedCloseError",
    "بي_ميم_كاش_يكسيبتيونس_ميمكاتش_يليجال_ينبوت_خطأ": "pymemcache.exceptions.MemcacheIllegalInputError",
}

PYMEMCACHE_CONSTS = {
    "بي_ميم_كاش_سيرد_FLAG_BYTES": "pymemcache.serde.FLAG_BYTES",
    "بي_ميم_كاش_سيرد_FLAG_LONG": "pymemcache.serde.FLAG_LONG",
    "بي_ميم_كاش_سيرد_FLAG_TEXT": "pymemcache.serde.FLAG_TEXT",
    "بي_ميم_كاش_سيرد_FLAG_بيكل": "pymemcache.serde.FLAG_PICKLE",
    "بي_ميم_كاش_سيرد_FLAG_كومبريسيد": "pymemcache.serde.FLAG_COMPRESSED",
    "بي_ميم_كاش_سيرد_FLAG_ينتيجير": "pymemcache.serde.FLAG_INTEGER",
    "بي_ميم_كاش_سيرد_افتراضي_بيكل_فيرسيون": "pymemcache.serde.DEFAULT_PICKLE_VERSION",
    "بي_ميم_كاش_كلينت_أساس_RECV_SIZE": "pymemcache.client.base.RECV_SIZE",
}

IMPORT_MODULES = ['pymemcache', 'pymemcache.client.base', 'pymemcache.client.hash', 'pymemcache.client.murmur3', 'pymemcache.client.rendezvous', 'pymemcache.client.retrying', 'pymemcache.exceptions', 'pymemcache.fallback', 'pymemcache.pool', 'pymemcache.serde']
IMPORT_CHECK = r"(?<![\w.])(?:pymemcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMEMCACHE_HELP = [
    "# pymemcache - عميل ميمكاش",
]

_PYMEMCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymemcache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMEMCACHE_CONSTS:
        return PYMEMCACHE_CONSTS[word]
    if word in PYMEMCACHE_FUNCS:
        return PYMEMCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMEMCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMEMCACHE_TOKEN.sub(_pymemcache_replace, text)
