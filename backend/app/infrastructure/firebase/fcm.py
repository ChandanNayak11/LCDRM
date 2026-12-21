"""Firebase Cloud Messaging (FCM) sender adapter.

Spec (Page 6): Uses firebase_admin.messaging.send() with deep-link data payloads
and surfaces UnregisteredError so expired device_tokens can be marked revoked.
"""
