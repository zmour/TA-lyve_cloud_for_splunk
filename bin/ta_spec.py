"""API description of this add-on, read by ta_core."""
ADDON = "TA-lyve_cloud_for_splunk"
ROOT = "ta_lyve_cloud_for_splunk"
STREAMS = {'lyve_cloud_s3': {'sourcetype': 'lyvecloud:audit',
                   's3_endpoint': 'https://s3.{region}.lyvecloud.seagate.com',
                   'spec': {'handler': 's3', 'format': 'auto', 'time': 'auditEntry.time'}}}
