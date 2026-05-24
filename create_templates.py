#!/usr/bin/env python3
"""Generate Jinja2-templated index.json and workload.json for all distributions."""

import json
import os

BASE_DIR = "/Users/rayshrey/osb-workloads"

# Field type definitions (same order as generators)
NUMERIC_FIELD_TYPES = [
    ("event_time", "date"), ("request_creation_time", "date"), ("client_event_time", "date"),
    ("event_ingested", "date"), ("pickup_datetime", "date"), ("dropoff_datetime", "date"),
    ("local_event_time", "date"), ("session_start_time", "date"), ("session_end_time", "date"),
    ("http_status_code", "integer"), ("response_size_bytes", "integer"), ("received_bytes", "integer"),
    ("sent_bytes", "integer"), ("counter_id", "integer"), ("region_id", "integer"),
    ("passenger_count", "integer"), ("connect_timing_ms", "integer"), ("dns_timing_ms", "integer"),
    ("fetch_timing_ms", "integer"), ("send_timing_ms", "integer"), ("response_start_timing_ms", "integer"),
    ("response_end_timing_ms", "integer"), ("elb_status_code", "short"), ("target_status_code", "short"),
    ("resolution_width", "short"), ("resolution_height", "short"), ("resolution_depth", "short"),
    ("window_client_width", "short"), ("window_client_height", "short"), ("client_timezone", "short"),
    ("age", "short"), ("income", "short"), ("history_length", "short"), ("adv_engine_id", "short"),
    ("search_engine_id", "short"), ("traffic_source_id", "short"), ("social_source_network_id", "short"),
    ("os_id", "short"), ("user_agent_id", "short"), ("user_agent_major", "short"),
    ("flash_major", "short"), ("flash_minor", "short"), ("net_major", "short"), ("net_minor", "short"),
    ("user_id", "long"), ("watch_id", "long"), ("session_id", "long"), ("request_id", "long"),
    ("referer_hash", "long"), ("url_hash", "long"), ("unique_id", "long"), ("param_price", "long"),
    ("code_version", "integer"), ("ip_network_id", "integer"), ("remote_ip_int", "integer"),
    ("counter_class", "short"), ("referer_category_id", "short"), ("url_category_id", "short"),
    ("referer_region_id", "integer"), ("url_region_id", "integer"), ("hid", "integer"),
    ("clid", "integer"), ("opener_name", "integer"), ("http_error", "short"),
    ("robotness", "short"), ("good_event", "short"),
    ("request_processing_time_ms", "float"), ("target_processing_time_ms", "float"),
    ("response_processing_time_ms", "float"),
    ("trip_distance", "scaled_float"), ("fare_amount", "scaled_float"),
    ("total_amount", "scaled_float"), ("surcharge", "scaled_float"),
    ("tolls_amount", "scaled_float"), ("tax_amount", "scaled_float"),
    ("tip_amount", "half_float"), ("cpu_percent", "half_float"), ("memory_used_mb", "float"),
    ("is_mobile", "boolean"), ("is_download", "boolean"), ("is_event", "boolean"),
    ("is_link", "boolean"), ("is_not_bounce", "boolean"), ("is_refresh", "boolean"),
    ("is_artificial", "boolean"), ("has_gclid", "boolean"), ("cookie_enable", "boolean"),
    ("java_enable", "boolean"), ("javascript_enable", "boolean"), ("dont_count_hits", "boolean"),
    ("is_old_counter", "boolean"), ("is_parameter", "boolean"),
    ("metrics_size", "long"), ("metrics_tmin", "long"), ("queue_depth", "integer"),
    ("retry_count", "short"), ("connection_count", "integer"), ("thread_count", "integer"),
    ("disk_io_ops", "long"), ("error_count", "short"), ("gc_pause_ms", "float"),
    ("heap_used_percent", "float"),
]

TEXT_FIELD_TYPES = [
    ("client_ip", "ip"), ("target_ip", "ip"), ("source_ip", "ip"),
    ("destination_ip", "ip"), ("proxy_ip", "ip"),
    ("request_path", "text"), ("request_line", "text"), ("referrer_url", "text"),
    ("original_url", "text"), ("message", "text"), ("error_message", "text"),
    ("log_message", "match_only_text"), ("user_agent_string", "text"),
    ("stack_trace", "match_only_text"), ("request_body", "match_only_text"),
    ("response_body", "match_only_text"), ("search_phrase", "text"), ("page_title", "text"),
    ("http_method", "keyword"), ("http_version", "keyword"), ("protocol_type", "keyword"),
    ("ssl_cipher", "keyword"), ("ssl_protocol", "keyword"), ("country_name", "keyword"),
    ("city_name", "keyword"), ("browser_country", "keyword"), ("browser_language", "keyword"),
    ("hit_color", "keyword"), ("page_charset", "keyword"), ("param_currency", "keyword"),
    ("mobile_phone_model", "keyword"), ("utm_source", "keyword"), ("utm_medium", "keyword"),
    ("utm_campaign", "keyword"), ("utm_content", "keyword"), ("utm_term", "keyword"),
    ("openstat_service_name", "keyword"), ("openstat_campaign_id", "keyword"),
    ("openstat_ad_id", "keyword"), ("openstat_source_id", "keyword"),
    ("social_source_page", "keyword"), ("param_order_id", "keyword"),
    ("trace_id", "keyword"), ("target_group_arn", "keyword"), ("conn_trace_id", "keyword"),
    ("actions_executed", "keyword"), ("error_reason", "keyword"), ("classification", "keyword"),
    ("classification_reason", "keyword"), ("redirect_url", "keyword"), ("elb_name", "keyword"),
    ("agent_name", "keyword"), ("agent_type", "keyword"), ("agent_version", "keyword"),
    ("agent_id", "keyword"), ("agent_ephemeral_id", "keyword"), ("cloud_region", "keyword"),
    ("log_group", "keyword"), ("log_stream", "keyword"), ("event_dataset", "keyword"),
    ("event_id", "keyword"), ("input_type", "keyword"), ("log_file_path", "keyword"),
    ("process_name", "keyword"), ("tags", "keyword"), ("ecs_version", "keyword"),
    ("meta_file", "keyword"), ("useragent_name", "keyword"), ("useragent_os", "keyword"),
    ("useragent_os_name", "keyword"), ("cab_color", "keyword"), ("payment_type", "keyword"),
    ("trip_type", "keyword"), ("rate_code_id", "keyword"), ("vendor_id", "keyword"),
    ("vendor_name", "keyword"), ("store_and_fwd_flag", "keyword"),
    ("data_stream_dataset", "constant_keyword"), ("data_stream_namespace", "constant_keyword"),
    ("data_stream_type", "constant_keyword"), ("environment", "constant_keyword"),
    ("service_name", "keyword"), ("hostname", "keyword"), ("cluster_name", "keyword"),
    ("availability_zone", "keyword"), ("instance_type", "keyword"), ("container_id", "keyword"),
    ("pod_name", "keyword"), ("namespace", "keyword"), ("correlation_id", "keyword"),
    ("span_id", "keyword"), ("parent_span_id", "keyword"), ("request_url", "wildcard"),
    ("referer_path", "wildcard"), ("log_level", "keyword"), ("response_content_type", "keyword"),
    ("request_content_type", "keyword"), ("cache_status", "keyword"), ("tls_version", "keyword"),
    ("forwarded_for", "keyword"),
]

CONSTANT_KEYWORD_VALUES = {
    "data_stream_dataset": "benchmarks",
    "data_stream_namespace": "default",
    "data_stream_type": "logs",
    "environment": "production",
}

DISTRIBUTIONS = [
    ("dist-000-100", 0, 100),
    ("dist-010-090", 10, 90),
    ("dist-025-075", 25, 75),
    ("dist-050-050", 50, 50),
    ("dist-075-025", 75, 25),
    ("dist-090-010", 90, 10),
    ("dist-100-000", 100, 0),
]


def build_index_json(num_text, num_numeric):
    """Build Jinja2-templated index.json content."""
    # Build properties section
    props_lines = []
    # @timestamp is always first
    props_lines.append('      "@timestamp": { "type": "date", "format": "epoch_millis" }')

    for i in range(num_numeric):
        name, ftype = NUMERIC_FIELD_TYPES[i]
        if ftype == "scaled_float":
            props_lines.append(f'      "{name}": {{ "type": "scaled_float", "scaling_factor": 100 }}')
        elif ftype == "date":
            props_lines.append(f'      "{name}": {{ "type": "date", "format": "epoch_millis" }}')
        else:
            props_lines.append(f'      "{name}": {{ "type": "{ftype}" }}')

    for i in range(num_text):
        name, ftype = TEXT_FIELD_TYPES[i]
        if ftype == "constant_keyword":
            val = CONSTANT_KEYWORD_VALUES[name]
            props_lines.append(f'      "{name}": {{ "type": "constant_keyword", "value": "{val}" }}')
        else:
            props_lines.append(f'      "{name}": {{ "type": "{ftype}" }}')

    properties_block = ",\n".join(props_lines)

    template = f"""{{% import "benchmark.helpers" as benchmark with context %}}
{{
  "settings": {{
    "index.number_of_shards": {{{{ number_of_shards | default(1) }}}},
    "index.number_of_replicas": {{{{ number_of_replicas | default(0) }}}}
    {{% if index_sort | default(false) %}}
    ,"index.sort.field": "@timestamp"
    ,"index.sort.order": "asc"
    {{% endif %}}
    {{% if pluggable_dataformat | default(false) %}}
    ,"index.pluggable.dataformat.enabled": true
    ,"index.pluggable.dataformat": "composite"
    ,"index.composite.primary_data_format": "parquet"
    {{% if secondary_data_format | default("lucene") != "none" %}}
    ,"index.composite.secondary_data_formats": ["{{{{ secondary_data_format | default('lucene') }}}}"]
    {{% endif %}}
    {{% endif %}}
  }},
  "mappings": {{
    "dynamic": "strict",
    "properties": {{
{properties_block}
    }}
  }}
}}"""
    return template


def build_workload_json(name, num_text, num_numeric, doc_count=10000000, compressed_bytes=0):
    """Build Jinja2-templated workload.json content."""
    template = f"""{{% import "benchmark.helpers" as benchmark with context %}}
{{
  "version": 2,
  "description": "Synthetic workload: {num_text}% text / {num_numeric}% numeric (101 fields total, mandatory @timestamp). Pluggable-dataformat compatible.",
  "indices": [
    {{
      "name": "{name}",
      "body": "index.json"
    }}
  ],
  "corpora": [
    {{
      "name": "{name}",
      "documents": [
        {{
          "source-file": "documents.json.gz",
          "document-count": {doc_count},
          "compressed-bytes": {compressed_bytes}
        }}
      ]
    }}
  ],
  "operations": [
    {{ "name": "delete-index", "operation-type": "delete-index" }},
    {{ "name": "create-index", "operation-type": "create-index" }},
    {{ "name": "check-cluster-health", "operation-type": "cluster-health", "request-params": {{ "wait_for_status": "{{{{ cluster_health | default('green') }}}}" }}, "retry-until-success": true }},
    {{ "name": "index-append", "operation-type": "bulk", "bulk-size": {{{{ bulk_size | default(5000) }}}}, "ingest-percentage": {{{{ ingest_percentage | default(100) }}}} }},
    {{ "name": "refresh", "operation-type": "refresh" }},
    {{ "name": "force-merge", "operation-type": "force-merge", "request-timeout": 7200 }},
    {{ "name": "refresh-after-force-merge", "operation-type": "refresh" }},
    {{ "name": "wait-until-merges-finish", "operation-type": "index-stats", "index": "_all", "condition": {{ "path": "_all.total.merges.current", "expected-value": 0 }}, "retry-until-success": true, "include-in-reporting": false }}
  ],
  "test_procedures": [
    {{
      "name": "append-no-sort",
      "description": "Ingest without index sorting or pluggable dataformat",
      "default": true,
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }},
    {{
      "name": "append-sorted",
      "description": "Ingest with index sorting on @timestamp (no pluggable dataformat)",
      "default": false,
      "parameters": {{
        "index_sort": true
      }},
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }},
    {{
      "name": "append-parquet-only-sorted",
      "description": "Ingest with sorted index + pluggable dataformat (parquet only, no secondary)",
      "default": false,
      "parameters": {{
        "index_sort": true,
        "pluggable_dataformat": true,
        "secondary_data_format": "none"
      }},
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }},
    {{
      "name": "append-parquet-only-unsorted",
      "description": "Ingest without sorting + pluggable dataformat (parquet only, no secondary)",
      "default": false,
      "parameters": {{
        "pluggable_dataformat": true,
        "secondary_data_format": "none"
      }},
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }},
    {{
      "name": "append-parquet-lucene-sorted",
      "description": "Ingest with sorted index + pluggable dataformat (parquet primary + lucene secondary)",
      "default": false,
      "parameters": {{
        "index_sort": true,
        "pluggable_dataformat": true,
        "secondary_data_format": "lucene"
      }},
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }},
    {{
      "name": "append-parquet-lucene-unsorted",
      "description": "Ingest without sorting + pluggable dataformat (parquet primary + lucene secondary)",
      "default": false,
      "parameters": {{
        "pluggable_dataformat": true,
        "secondary_data_format": "lucene"
      }},
      "schedule": [
        {{ "operation": "delete-index" }},
        {{ "operation": "create-index" }},
        {{ "operation": "check-cluster-health" }},
        {{ "operation": "index-append", "warmup-time-period": {{{{ warmup_time_period | default(120) }}}}, "clients": {{{{ bulk_indexing_clients | default(8) }}}}, "ignore-response-error-level": "{{{{ error_level | default('non-fatal') }}}}" }},
        {{ "operation": "refresh" }},
        {{ "operation": "force-merge" }},
        {{ "operation": "refresh-after-force-merge" }},
        {{ "operation": "wait-until-merges-finish" }}
      ]
    }}
  ]
}}"""
    return template


if __name__ == "__main__":
    for name, num_text, num_numeric in DISTRIBUTIONS:
        out_dir = os.path.join(BASE_DIR, name)
        os.makedirs(out_dir, exist_ok=True)

        # Write index.json
        with open(os.path.join(out_dir, "index.json"), "w") as f:
            f.write(build_index_json(num_text, num_numeric))

        # Write workload.json (with placeholder compressed_bytes, updated after generation)
        with open(os.path.join(out_dir, "workload.json"), "w") as f:
            f.write(build_workload_json(name, num_text, num_numeric, doc_count=10000000, compressed_bytes=0))

        print(f"✓ {name}: index.json + workload.json (101 fields: 1 @timestamp + {num_numeric} numeric + {num_text} text)")

    print("\nDone!")
