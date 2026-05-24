"""Field generators for OSB workload data generation."""

import random
import string
import json
import numpy as np

# === VOCABULARIES ===
HTTP_METHODS = ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"]
HTTP_VERSIONS = ["HTTP/1.0", "HTTP/1.1", "HTTP/2.0"]
PROTOCOL_TYPES = ["http", "https", "h2", "grpcs", "ws", "wss"]
SSL_CIPHERS = ["ECDHE-RSA-AES128-GCM-SHA256", "ECDHE-RSA-AES256-GCM-SHA384", "AES128-SHA", "AES256-SHA256", "ECDHE-ECDSA-AES128-GCM-SHA256"]
SSL_PROTOCOLS = ["TLSv1.2", "TLSv1.3", "TLSv1.1"]
COUNTRIES = ["United States", "Germany", "Japan", "United Kingdom", "France", "Canada", "Australia", "Brazil", "India", "China", "South Korea", "Netherlands", "Sweden", "Singapore", "Ireland"]
CITIES = ["New York", "Berlin", "Tokyo", "London", "Paris", "Toronto", "Sydney", "Sao Paulo", "Mumbai", "Shanghai", "Seoul", "Amsterdam", "Stockholm", "Singapore", "Dublin", "San Francisco", "Chicago", "Frankfurt", "Osaka", "Melbourne"]
BROWSER_COUNTRIES = ["US", "DE", "JP", "GB", "FR", "CA", "AU", "BR", "IN", "CN", "KR", "NL", "SE", "SG", "IE"]
BROWSER_LANGS = ["en", "de", "ja", "fr", "es", "pt", "zh", "ko", "nl", "sv", "it", "ru", "ar", "hi", "pl"]
HIT_COLORS = ["0", "1", "2", "3", "4", "5"]
CHARSETS = ["UTF-8", "ISO-8859-1", "windows-1252", "UTF-16", "ASCII"]
CURRENCIES = ["USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF", "CNY", "INR", "BRL"]
PHONE_MODELS = ["iPhone", "Samsung Galaxy", "Pixel", "OnePlus", "Xiaomi", "Huawei", "Nokia", "Sony Xperia", "LG", "Motorola"]
UTM_SOURCES = ["google", "facebook", "twitter", "linkedin", "email", "direct", "bing", "reddit", "instagram", "tiktok", "youtube", "newsletter", "partner", "affiliate", "organic"]
UTM_MEDIUMS = ["cpc", "organic", "social", "email", "referral", "display", "video", "affiliate", "push", "sms"]
UTM_CAMPAIGNS = ["spring_sale", "black_friday", "product_launch", "brand_awareness", "retargeting", "holiday_2024", "summer_promo", "back_to_school", "cyber_monday", "new_year"]
OPENSTAT_SERVICES = ["yandex", "google", "mail.ru", "rambler", "begun"]
OPENSTAT_CAMPAIGNS = ["camp_001", "camp_002", "camp_003", "camp_004", "camp_005"]
OPENSTAT_ADS = ["ad_banner_1", "ad_text_2", "ad_video_3", "ad_native_4", "ad_popup_5"]
OPENSTAT_SOURCES = ["search", "context", "social", "direct", "referral"]
SOCIAL_PAGES = ["facebook.com/page1", "twitter.com/user1", "vk.com/group1", "instagram.com/brand", "linkedin.com/company"]
ACTIONS = ["forward", "waf,forward", "redirect", "fixed-response", "authenticate,forward"]
ERROR_REASONS = ["-", "AuthInvalidCookie", "AuthTokenEpRequestTimeout", "LambdaInvalidResponse", "LambdaAccessDenied"]
CLASSIFICATIONS = ["-", "Acceptable", "Ambiguous", "Severe"]
CLASSIFICATION_REASONS = ["-", "BadVersion", "SpaceInUri", "NonCompliantVersion", "AmbiguousUri"]
AGENT_NAMES = ["filebeat", "metricbeat", "heartbeat", "auditbeat", "packetbeat", "winlogbeat", "journalbeat", "functionbeat"]
AGENT_TYPES = ["filebeat", "metricbeat", "heartbeat"]
AGENT_VERSIONS = ["8.11.0", "8.10.4", "8.9.2", "7.17.15", "8.12.0"]
CLOUD_REGIONS = ["us-east-1", "us-west-2", "eu-west-1", "eu-central-1", "ap-southeast-1", "ap-northeast-1", "ap-south-1", "sa-east-1", "ca-central-1", "eu-north-1"]
LOG_GROUPS = ["/aws/lambda/my-function", "/aws/ecs/my-service", "/aws/apigateway/my-api", "/aws/rds/my-db", "/aws/eks/my-cluster"]
EVENT_DATASETS = ["aws.cloudwatch_logs", "aws.elb_logs", "aws.vpc_flow_logs", "system.syslog", "nginx.access"]
INPUT_TYPES = ["log", "s3", "cloudwatch", "kafka", "tcp", "udp"]
PROCESS_NAMES = ["java", "python", "node", "nginx", "apache", "envoy", "haproxy", "redis", "postgres", "mongod"]
USERAGENT_NAMES = ["Chrome", "Firefox", "Safari", "Edge", "Opera", "curl", "wget", "Python-urllib", "Go-http-client", "Apache-HttpClient"]
USERAGENT_OS = ["Windows 10", "macOS 14", "Linux", "iOS 17", "Android 14", "Ubuntu 22.04", "CentOS 8", "Debian 12"]
USERAGENT_OS_NAMES = ["Windows", "macOS", "Linux", "iOS", "Android"]
CAB_COLORS = ["yellow", "green"]
PAYMENT_TYPES = ["credit_card", "cash", "no_charge", "dispute", "unknown"]
TRIP_TYPES = ["street_hail", "dispatch"]
RATE_CODES = ["standard", "jfk", "newark", "nassau_westchester", "negotiated", "group_ride"]
VENDOR_IDS = ["CMT", "VTS", "DDS"]
VENDOR_NAMES = ["Creative Mobile Technologies", "VeriFone Transportation Systems", "Digital Dispatch Systems"]
SERVICE_NAMES = ["api-gateway", "user-service", "payment-service", "order-service", "inventory-service", "notification-service", "auth-service", "search-service"]
HOSTNAMES = [f"ip-10-0-1-{i}.ec2.internal" for i in range(1, 51)]
CLUSTER_NAMES = ["prod-cluster-1", "prod-cluster-2", "staging-cluster-1", "dev-cluster-1"]
AZS = ["us-east-1a", "us-east-1b", "us-east-1c", "us-west-2a", "us-west-2b", "us-west-2c", "eu-west-1a", "eu-west-1b"]
INSTANCE_TYPES = ["m5.xlarge", "m5.2xlarge", "c5.xlarge", "r5.xlarge", "t3.medium", "m6i.xlarge", "c6i.2xlarge"]
LOG_LEVELS = ["INFO", "WARN", "ERROR", "DEBUG", "TRACE", "FATAL"]
CONTENT_TYPES = ["application/json", "text/html", "text/plain", "application/xml", "application/octet-stream", "multipart/form-data"]
CACHE_STATUSES = ["HIT", "MISS", "EXPIRED", "STALE", "BYPASS", "REVALIDATED"]
TLS_VERSIONS = ["TLSv1.2", "TLSv1.3"]
PATH_SEGMENTS = ["api", "v1", "v2", "users", "orders", "products", "search", "auth", "health", "metrics", "admin", "config", "status", "events", "logs", "data", "export", "import", "batch", "stream"]
EXTENSIONS = ["", ".html", ".json", ".xml", ".css", ".js", ".png", ".jpg", ".gif", ".svg"]
MSG_TEMPLATES = [
    "Request processed successfully in {}ms for endpoint {}",
    "Connection established from {} to target {}",
    "Cache {} for key {} ttl={}s",
    "Rate limit exceeded for client {} on endpoint {}",
    "Upstream timeout after {}ms connecting to {}",
    "Health check passed for service {} on port {}",
    "Authentication successful for user {} from {}",
    "Retry attempt {} of {} for request to {}",
    "Circuit breaker {} for service {} after {} failures",
    "Load balancer routing request to {} weight={}",
]


# === HELPER FUNCTIONS ===

def random_ip():
    return f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

def random_url_path():
    depth = random.randint(1, 4)
    parts = random.choices(PATH_SEGMENTS, k=depth)
    path = "/" + "/".join(parts)
    if random.random() < 0.3:
        path += random.choice(EXTENSIONS)
    if random.random() < 0.2:
        path += "?id=" + str(random.randint(1, 100000))
    return path

def random_request_line():
    return f"{random.choice(HTTP_METHODS)} {random_url_path()} {random.choice(HTTP_VERSIONS)}"

def random_user_agent():
    """Generate a full-length realistic user agent string (~150-200 chars)."""
    templates = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{}.0.{}.{} Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{}.{} Safari/605.1.15",
        "Mozilla/5.0 (X11; Linux x86_64; rv:{}.0) Gecko/20100101 Firefox/{}.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{}.0.{}.{} Safari/537.36 Edg/{}.0.{}.{}",
        "Mozilla/5.0 (iPhone; CPU iPhone OS {}_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{}.0 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Linux; Android {}; SM-G99{}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{}.0.{}.{} Mobile Safari/537.36",
    ]
    tmpl = random.choice(templates)
    nums = [random.randint(90, 125) if i < 2 else random.randint(1000, 9999) if i < 4 else random.randint(10, 99) for i in range(tmpl.count("{}"))]
    return tmpl.format(*nums)

def random_message():
    """Generate a realistic multi-part log message (200-400 chars)."""
    ts_str = f"2024-01-{random.randint(1,28):02d}T{random.randint(0,23):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}.{random.randint(100,999)}Z"
    level = random.choice(LOG_LEVELS)
    svc = random.choice(SERVICE_NAMES)
    tid = random.randbytes(8).hex()
    parts = [f"[{ts_str}] [{level}] [{svc}] [tid={tid}]"]
    tmpl = random.choice(MSG_TEMPLATES)
    fills = []
    for _ in range(tmpl.count("{}")):
        r = random.random()
        if r < 0.3:
            fills.append(str(random.randint(1, 5000)))
        elif r < 0.6:
            fills.append(random_ip())
        else:
            fills.append(random.choice(PATH_SEGMENTS))
    parts.append(tmpl.format(*fills))
    parts.append(f"request_id={random.randbytes(16).hex()} client={random_ip()} latency={random.randint(1,9999)}ms")
    if random.random() < 0.4:
        parts.append(f"upstream={random.choice(SERVICE_NAMES)}.internal:{random.randint(8000,9999)} retries={random.randint(0,3)}")
    return " ".join(parts)

def random_trace_id():
    return f"Root=1-{random.randint(60000000,69999999):08x}-{random.randbytes(12).hex()}"

def random_arn():
    account = random.randint(100000000000, 999999999999)
    region = random.choice(CLOUD_REGIONS)
    return f"arn:aws:elasticloadbalancing:{region}:{account}:targetgroup/my-tg/{random.randbytes(8).hex()}"

def random_container_id():
    return random.randbytes(16).hex()[:12]

def random_log_message():
    """Generate a verbose multi-line log message (300-600 chars)."""
    lines = [random_message()]
    lines.append(f"  trace_id={random_trace_id()} span_id={random.randbytes(8).hex()} parent_span={random.randbytes(8).hex()}")
    lines.append(f"  method={random.choice(HTTP_METHODS)} path={random_url_path()} status={random.choice([200,201,204,400,404,500,502,503])}")
    lines.append(f"  duration_ms={random.randint(1,9999)} bytes_in={random.randint(0,50000)} bytes_out={random.randint(0,500000)}")
    if random.random() < 0.4:
        lines.append(f"  headers={{\"Content-Type\": \"{random.choice(CONTENT_TYPES)}\", \"X-Request-ID\": \"{random.randbytes(16).hex()}\", \"X-Forwarded-For\": \"{random_ip()}, {random_ip()}\"}}")
    if random.random() < 0.3:
        lines.append(f"  error_details={{\"code\": \"{random.choice(['TIMEOUT','CONN_REFUSED','DNS_FAIL','TLS_HANDSHAKE','CIRCUIT_OPEN'])}\", \"message\": \"upstream {random.choice(SERVICE_NAMES)} not responding after {random.randint(1000,30000)}ms\"}}")
    return "\n".join(lines)

def random_stack_trace():
    """Generate a realistic Java/Python stack trace (500-2000 chars), present ~25% of time."""
    exceptions = ["NullPointerException", "IOException", "TimeoutException", "ConnectionRefusedException", "OutOfMemoryError", "IllegalStateException", "ConcurrentModificationException", "SocketTimeoutException"]
    packages = ["com.amazon.service", "org.apache.http.impl.conn", "java.util.concurrent", "io.netty.channel", "com.amazonaws.services.dynamodbv2", "org.opensearch.action.bulk", "com.amazon.coral.service", "software.amazon.awssdk.core.internal"]
    classes = ["RequestHandler", "PoolingHttpClientConnectionManager", "ThreadPoolExecutor$Worker", "AbstractChannelHandlerContext", "DynamoDbClient", "BulkProcessor", "HttpHandler", "RetryPolicy"]
    methods = ["process", "execute", "run", "channelRead", "putItem", "bulk", "handleRequest", "shouldRetry"]
    exc = random.choice(exceptions)
    msg = f"Failed to {random.choice(['connect to','process request from','write to','read from'])} {random.choice(SERVICE_NAMES)}.internal:{random.randint(8000,9999)} after {random.randint(1,30)}s timeout"
    lines = [f"java.lang.{exc}: {msg}"]
    depth = random.randint(8, 20)
    for i in range(depth):
        pkg = random.choice(packages)
        cls = random.choice(classes)
        method = random.choice(methods)
        line_no = random.randint(50, 1500)
        lines.append(f"\tat {pkg}.{cls}.{method}({cls}.java:{line_no})")
    if random.random() < 0.5:
        caused_by = random.choice(["java.net.SocketTimeoutException: Read timed out", "java.io.IOException: Connection reset by peer", "javax.net.ssl.SSLHandshakeException: Remote host terminated the handshake"])
        lines.append(f"Caused by: {caused_by}")
        for i in range(random.randint(3, 8)):
            pkg = random.choice(packages)
            cls = random.choice(classes)
            lines.append(f"\tat {pkg}.{cls}.{random.choice(methods)}({cls}.java:{random.randint(50,800)})")
        lines.append(f"\t... {random.randint(10,40)} more")
    return "\n".join(lines)


# === NUMERIC FIELD GENERATORS (ordered list of 100) ===
# Each entry: (field_name, generator_function)
# Generator takes (rng, ts) and returns value

NUMERIC_FIELD_GENERATORS = [
    ("event_time", lambda rng, ts: int(ts + rng.integers(-1000, 1000))),
    ("request_creation_time", lambda rng, ts: int(ts - rng.integers(10, 500))),
    ("client_event_time", lambda rng, ts: int(ts + rng.integers(-5000, 5000))),
    ("event_ingested", lambda rng, ts: int(ts + rng.integers(100, 10000))),
    ("pickup_datetime", lambda rng, ts: int(ts - rng.integers(0, 3600000))),
    ("dropoff_datetime", lambda rng, ts: int(ts - rng.integers(0, 1800000))),
    ("local_event_time", lambda rng, ts: int(ts + rng.integers(-36000000, 36000000))),
    ("session_start_time", lambda rng, ts: int(ts - rng.integers(0, 7200000))),
    ("session_end_time", lambda rng, ts: int(ts + rng.integers(0, 7200000))),
    ("http_status_code", lambda rng, ts: int(rng.choice([200,200,200,200,201,204,301,302,304,400,401,403,404,500,502,503]))),
    ("response_size_bytes", lambda rng, ts: int(rng.integers(0, 500000))),
    ("received_bytes", lambda rng, ts: int(rng.integers(0, 100000))),
    ("sent_bytes", lambda rng, ts: int(rng.integers(0, 1000000))),
    ("counter_id", lambda rng, ts: int(rng.integers(1, 5000000))),
    ("region_id", lambda rng, ts: int(rng.integers(1, 300))),
    ("passenger_count", lambda rng, ts: int(rng.integers(1, 7))),
    ("connect_timing_ms", lambda rng, ts: int(rng.integers(0, 500))),
    ("dns_timing_ms", lambda rng, ts: int(rng.integers(0, 200))),
    ("fetch_timing_ms", lambda rng, ts: int(rng.integers(10, 5000))),
    ("send_timing_ms", lambda rng, ts: int(rng.integers(0, 100))),
    ("response_start_timing_ms", lambda rng, ts: int(rng.integers(1, 3000))),
    ("response_end_timing_ms", lambda rng, ts: int(rng.integers(10, 5000))),
    ("elb_status_code", lambda rng, ts: int(rng.choice([200,200,200,301,302,400,403,404,500,502,503]))),
    ("target_status_code", lambda rng, ts: int(rng.choice([200,200,200,200,201,204,400,404,500,503]))),
    ("resolution_width", lambda rng, ts: int(rng.choice([1920,1366,1440,1536,2560,3840,1280,1024]))),
    ("resolution_height", lambda rng, ts: int(rng.choice([1080,768,900,864,1440,2160,720,600]))),
    ("resolution_depth", lambda rng, ts: int(rng.choice([24,32,16]))),
    ("window_client_width", lambda rng, ts: int(rng.integers(320, 2560))),
    ("window_client_height", lambda rng, ts: int(rng.integers(480, 1440))),
    ("client_timezone", lambda rng, ts: int(rng.integers(-12, 13))),
    ("age", lambda rng, ts: int(rng.integers(0, 100))),
    ("income", lambda rng, ts: int(rng.integers(0, 10))),
    ("history_length", lambda rng, ts: int(rng.integers(0, 500))),
    ("adv_engine_id", lambda rng, ts: int(rng.integers(0, 30))),
    ("search_engine_id", lambda rng, ts: int(rng.integers(0, 100))),
    ("traffic_source_id", lambda rng, ts: int(rng.integers(0, 20))),
    ("social_source_network_id", lambda rng, ts: int(rng.integers(0, 30))),
    ("os_id", lambda rng, ts: int(rng.integers(0, 50))),
    ("user_agent_id", lambda rng, ts: int(rng.integers(0, 200))),
    ("user_agent_major", lambda rng, ts: int(rng.integers(50, 130))),
    ("flash_major", lambda rng, ts: int(rng.integers(0, 35))),
    ("flash_minor", lambda rng, ts: int(rng.integers(0, 10))),
    ("net_major", lambda rng, ts: int(rng.integers(0, 10))),
    ("net_minor", lambda rng, ts: int(rng.integers(0, 10))),
    ("user_id", lambda rng, ts: int(rng.integers(1, 10000000000))),
    ("watch_id", lambda rng, ts: int(rng.integers(1, 10000000000000))),
    ("session_id", lambda rng, ts: int(rng.integers(1, 10000000000))),
    ("request_id", lambda rng, ts: int(rng.integers(1, 10000000000000))),
    ("referer_hash", lambda rng, ts: int(rng.integers(0, 2**62))),
    ("url_hash", lambda rng, ts: int(rng.integers(0, 2**62))),
    ("unique_id", lambda rng, ts: int(rng.integers(1, 2**62))),
    ("param_price", lambda rng, ts: int(rng.integers(0, 100000))),
    ("code_version", lambda rng, ts: int(rng.integers(1, 50000))),
    ("ip_network_id", lambda rng, ts: int(rng.integers(0, 1000000))),
    ("remote_ip_int", lambda rng, ts: int(rng.integers(16777216, 3758096383))),
    ("counter_class", lambda rng, ts: int(rng.integers(0, 10))),
    ("referer_category_id", lambda rng, ts: int(rng.integers(0, 500))),
    ("url_category_id", lambda rng, ts: int(rng.integers(0, 500))),
    ("referer_region_id", lambda rng, ts: int(rng.integers(0, 50000))),
    ("url_region_id", lambda rng, ts: int(rng.integers(0, 50000))),
    ("hid", lambda rng, ts: int(rng.integers(0, 10000000))),
    ("clid", lambda rng, ts: int(rng.integers(0, 5000000))),
    ("opener_name", lambda rng, ts: int(rng.integers(0, 500))),
    ("http_error", lambda rng, ts: int(rng.integers(0, 5))),
    ("robotness", lambda rng, ts: int(rng.integers(0, 3))),
    ("good_event", lambda rng, ts: int(rng.choice([0,1,1,1,1]))),
    ("request_processing_time_ms", lambda rng, ts: round(float(rng.exponential(50)), 3)),
    ("target_processing_time_ms", lambda rng, ts: round(float(rng.exponential(100)), 3)),
    ("response_processing_time_ms", lambda rng, ts: round(float(rng.exponential(20)), 3)),
    ("trip_distance", lambda rng, ts: round(float(rng.exponential(3.0)), 2)),
    ("fare_amount", lambda rng, ts: round(float(rng.uniform(2.5, 200.0)), 2)),
    ("total_amount", lambda rng, ts: round(float(rng.uniform(3.0, 260.0)), 2)),
    ("surcharge", lambda rng, ts: round(float(rng.choice([0,0,0,0.5,1.0,1.5])), 2)),
    ("tolls_amount", lambda rng, ts: round(float(rng.choice([0,0,0,0,0,5.54,10.50,2.50])), 2)),
    ("tax_amount", lambda rng, ts: round(float(rng.uniform(0, 5.0)), 2)),
    ("tip_amount", lambda rng, ts: round(float(rng.exponential(3.0)), 2)),
    ("cpu_percent", lambda rng, ts: round(float(rng.uniform(0, 100)), 2)),
    ("memory_used_mb", lambda rng, ts: round(float(rng.uniform(64, 16384)), 1)),
    ("is_mobile", lambda rng, ts: bool(rng.random() < 0.4)),
    ("is_download", lambda rng, ts: bool(rng.random() < 0.05)),
    ("is_event", lambda rng, ts: bool(rng.random() < 0.3)),
    ("is_link", lambda rng, ts: bool(rng.random() < 0.2)),
    ("is_not_bounce", lambda rng, ts: bool(rng.random() < 0.7)),
    ("is_refresh", lambda rng, ts: bool(rng.random() < 0.1)),
    ("is_artificial", lambda rng, ts: bool(rng.random() < 0.02)),
    ("has_gclid", lambda rng, ts: bool(rng.random() < 0.15)),
    ("cookie_enable", lambda rng, ts: bool(rng.random() < 0.9)),
    ("java_enable", lambda rng, ts: bool(rng.random() < 0.3)),
    ("javascript_enable", lambda rng, ts: bool(rng.random() < 0.95)),
    ("dont_count_hits", lambda rng, ts: bool(rng.random() < 0.05)),
    ("is_old_counter", lambda rng, ts: bool(rng.random() < 0.1)),
    ("is_parameter", lambda rng, ts: bool(rng.random() < 0.15)),
    ("metrics_size", lambda rng, ts: int(rng.integers(0, 50000000))),
    ("metrics_tmin", lambda rng, ts: int(rng.integers(0, 10000))),
    ("queue_depth", lambda rng, ts: int(rng.integers(0, 1000))),
    ("retry_count", lambda rng, ts: int(rng.choice([0,0,0,0,0,1,1,2,3]))),
    ("connection_count", lambda rng, ts: int(rng.integers(1, 5000))),
    ("thread_count", lambda rng, ts: int(rng.integers(1, 500))),
    ("disk_io_ops", lambda rng, ts: int(rng.integers(0, 100000))),
    ("error_count", lambda rng, ts: int(rng.choice([0,0,0,0,0,0,1,1,2,5]))),
    ("gc_pause_ms", lambda rng, ts: round(float(rng.exponential(15)), 1)),
    ("heap_used_percent", lambda rng, ts: round(float(rng.uniform(20, 95)), 1)),
]


def generate_numeric_fields(doc, doc_idx, rng, ts, count):
    """Generate `count` numeric fields into doc."""
    for i in range(count):
        name, gen = NUMERIC_FIELD_GENERATORS[i]
        doc[name] = gen(rng, ts)


# === TEXT FIELD GENERATORS (ordered list of 100) ===

TEXT_FIELD_GENERATORS = [
    ("client_ip", lambda rng: random_ip()),
    ("target_ip", lambda rng: random_ip()),
    ("source_ip", lambda rng: random_ip()),
    ("destination_ip", lambda rng: random_ip()),
    ("proxy_ip", lambda rng: random_ip()),
    ("request_path", lambda rng: random_url_path()),
    ("request_line", lambda rng: random_request_line()),
    ("referrer_url", lambda rng: "https://" + random.choice(["www.google.com/search?q="+"+".join(random.choices(PATH_SEGMENTS,k=3))+"&source=web&cd="+str(random.randint(1,20)), "facebook.com/l.php?u=https%3A%2F%2Fexample.com"+random_url_path()+"&h="+random.randbytes(16).hex(), "t.co/"+random.randbytes(5).hex(), "github.com/"+random.choice(["opensearch-project","aws","apache"])+"/"+random.choice(["OpenSearch","benchmark","lucene"])+"/issues/"+str(random.randint(1,5000))])),
    ("original_url", lambda rng: "https://www.example.com" + random_url_path()),
    ("message", lambda rng: random_message()),
    ("error_message", lambda rng: random_message() if rng.random() < 0.2 else ""),
    ("log_message", lambda rng: random_log_message()),
    ("user_agent_string", lambda rng: random_user_agent()),
    ("stack_trace", lambda rng: random_stack_trace() if rng.random() < 0.25 else ""),
    ("request_body", lambda rng: json.dumps({"action": random.choice(["create","update","delete","search"]), "resource": random.choice(PATH_SEGMENTS), "params": {"id": random.randint(1,99999), "name": random.choice(SERVICE_NAMES), "tags": random.choices(["prod","staging","canary","blue","green"], k=random.randint(1,3)), "config": {"timeout_ms": random.randint(100,30000), "retries": random.randint(0,5), "batch_size": random.randint(100,10000)}}}) if rng.random() < 0.4 else ""),
    ("response_body", lambda rng: json.dumps({"status": random.choice(["ok","error","partial"]), "code": random.randint(0,99), "data": {"items_processed": random.randint(0,10000), "duration_ms": random.randint(1,9999), "errors": [{"field": random.choice(PATH_SEGMENTS), "message": f"validation failed: expected {random.choice(['string','integer','boolean'])} got null"}] if rng.random() < 0.3 else []}}) if rng.random() < 0.3 else ""),
    ("search_phrase", lambda rng: " ".join(random.choices(PATH_SEGMENTS + ["opensearch","benchmark","performance","latency","throughput","cluster","index","shard","replica","node"], k=random.randint(3,8)))),
    ("page_title", lambda rng: " ".join(random.choices(["Home","Dashboard","Settings","Profile","Search","Results","Products","Orders","Analytics","Reports"], k=random.randint(1,3)))),
    ("http_method", lambda rng: random.choice(HTTP_METHODS)),
    ("http_version", lambda rng: random.choice(HTTP_VERSIONS)),
    ("protocol_type", lambda rng: random.choice(PROTOCOL_TYPES)),
    ("ssl_cipher", lambda rng: random.choice(SSL_CIPHERS)),
    ("ssl_protocol", lambda rng: random.choice(SSL_PROTOCOLS)),
    ("country_name", lambda rng: random.choice(COUNTRIES)),
    ("city_name", lambda rng: random.choice(CITIES)),
    ("browser_country", lambda rng: random.choice(BROWSER_COUNTRIES)),
    ("browser_language", lambda rng: random.choice(BROWSER_LANGS)),
    ("hit_color", lambda rng: random.choice(HIT_COLORS)),
    ("page_charset", lambda rng: random.choice(CHARSETS)),
    ("param_currency", lambda rng: random.choice(CURRENCIES)),
    ("mobile_phone_model", lambda rng: random.choice(PHONE_MODELS)),
    ("utm_source", lambda rng: random.choice(UTM_SOURCES)),
    ("utm_medium", lambda rng: random.choice(UTM_MEDIUMS)),
    ("utm_campaign", lambda rng: random.choice(UTM_CAMPAIGNS)),
    ("utm_content", lambda rng: random.choice(["banner_top","sidebar_left","footer_link","popup_modal","inline_text"])),
    ("utm_term", lambda rng: " ".join(random.choices(PATH_SEGMENTS, k=random.randint(1,3)))),
    ("openstat_service_name", lambda rng: random.choice(OPENSTAT_SERVICES)),
    ("openstat_campaign_id", lambda rng: random.choice(OPENSTAT_CAMPAIGNS)),
    ("openstat_ad_id", lambda rng: random.choice(OPENSTAT_ADS)),
    ("openstat_source_id", lambda rng: random.choice(OPENSTAT_SOURCES)),
    ("social_source_page", lambda rng: random.choice(SOCIAL_PAGES)),
    ("param_order_id", lambda rng: f"ORD-{random.randint(100000,999999)}"),
    ("trace_id", lambda rng: random_trace_id()),
    ("target_group_arn", lambda rng: random_arn()),
    ("conn_trace_id", lambda rng: random.randbytes(8).hex()),
    ("actions_executed", lambda rng: random.choice(ACTIONS)),
    ("error_reason", lambda rng: random.choice(ERROR_REASONS)),
    ("classification", lambda rng: random.choice(CLASSIFICATIONS)),
    ("classification_reason", lambda rng: random.choice(CLASSIFICATION_REASONS)),
    ("redirect_url", lambda rng: "https://redirect.example.com" + random_url_path() if rng.random() < 0.1 else "-"),
    ("elb_name", lambda rng: f"app/my-alb-{random.randint(1,10)}/{random.randbytes(8).hex()}"),
    ("agent_name", lambda rng: random.choice(AGENT_NAMES)),
    ("agent_type", lambda rng: random.choice(AGENT_TYPES)),
    ("agent_version", lambda rng: random.choice(AGENT_VERSIONS)),
    ("agent_id", lambda rng: random.randbytes(16).hex()),
    ("agent_ephemeral_id", lambda rng: random.randbytes(16).hex()),
    ("cloud_region", lambda rng: random.choice(CLOUD_REGIONS)),
    ("log_group", lambda rng: random.choice(LOG_GROUPS)),
    ("log_stream", lambda rng: f"{random.choice(HOSTNAMES)}/{random.choice(PROCESS_NAMES)}/{random.randbytes(4).hex()}"),
    ("event_dataset", lambda rng: random.choice(EVENT_DATASETS)),
    ("event_id", lambda rng: random.randbytes(16).hex()),
    ("input_type", lambda rng: random.choice(INPUT_TYPES)),
    ("log_file_path", lambda rng: f"/var/log/{random.choice(PROCESS_NAMES)}/{random.choice(['access','error','app','debug'])}.log"),
    ("process_name", lambda rng: random.choice(PROCESS_NAMES)),
    ("tags", lambda rng: random.choice(["production","staging","canary","blue","green","_grokparsefailure"])),
    ("ecs_version", lambda rng: random.choice(["1.12.0","8.11.0","1.10.0"])),
    ("meta_file", lambda rng: f"/data/{random.choice(EVENT_DATASETS).replace('.','/')}/{random.randint(1,100)}.json"),
    ("useragent_name", lambda rng: random.choice(USERAGENT_NAMES)),
    ("useragent_os", lambda rng: random.choice(USERAGENT_OS)),
    ("useragent_os_name", lambda rng: random.choice(USERAGENT_OS_NAMES)),
    ("cab_color", lambda rng: random.choice(CAB_COLORS)),
    ("payment_type", lambda rng: random.choice(PAYMENT_TYPES)),
    ("trip_type", lambda rng: random.choice(TRIP_TYPES)),
    ("rate_code_id", lambda rng: random.choice(RATE_CODES)),
    ("vendor_id", lambda rng: random.choice(VENDOR_IDS)),
    ("vendor_name", lambda rng: random.choice(VENDOR_NAMES)),
    ("store_and_fwd_flag", lambda rng: random.choice(["Y","N","N","N","N"])),
    ("data_stream_dataset", lambda rng: "benchmarks"),
    ("data_stream_namespace", lambda rng: "default"),
    ("data_stream_type", lambda rng: "logs"),
    ("environment", lambda rng: "production"),
    ("service_name", lambda rng: random.choice(SERVICE_NAMES)),
    ("hostname", lambda rng: random.choice(HOSTNAMES)),
    ("cluster_name", lambda rng: random.choice(CLUSTER_NAMES)),
    ("availability_zone", lambda rng: random.choice(AZS)),
    ("instance_type", lambda rng: random.choice(INSTANCE_TYPES)),
    ("container_id", lambda rng: random_container_id()),
    ("pod_name", lambda rng: f"{random.choice(SERVICE_NAMES)}-{random.randbytes(4).hex()[:8]}"),
    ("namespace", lambda rng: random.choice(["default","kube-system","monitoring","logging","app"])),
    ("correlation_id", lambda rng: random.randbytes(16).hex()),
    ("span_id", lambda rng: random.randbytes(8).hex()),
    ("parent_span_id", lambda rng: random.randbytes(8).hex()),
    ("request_url", lambda rng: "https://" + random.choice(SERVICE_NAMES) + ".internal" + random_url_path()),
    ("referer_path", lambda rng: random_url_path()),
    ("log_level", lambda rng: random.choice(LOG_LEVELS)),
    ("response_content_type", lambda rng: random.choice(CONTENT_TYPES)),
    ("request_content_type", lambda rng: random.choice(CONTENT_TYPES)),
    ("cache_status", lambda rng: random.choice(CACHE_STATUSES)),
    ("tls_version", lambda rng: random.choice(TLS_VERSIONS)),
    ("forwarded_for", lambda rng: f"{random_ip()}, {random_ip()}"),
]


def generate_text_fields(doc, rng, count):
    """Generate `count` text fields into doc."""
    for i in range(count):
        name, gen = TEXT_FIELD_GENERATORS[i]
        doc[name] = gen(rng)
