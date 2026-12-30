# Security and Privacy

- The application is intended to bind its local web server to loopback (127.0.0.1) only.
- Do not expose the service to a LAN or public interface by default.
- Never execute user-provided command strings; invoke external programs with argument arrays.
- Treat imported subtitle and JSON files as untrusted input and validate their structure.
- Do not collect telemetry or upload media.
- Do not store API keys or credentials in the repository.
- Keep temporary audio and intermediate files under a project-specific working directory.
- Provide a clear way to remove intermediate files.
- Manual ChatGPT translation is an explicit user action; only the selected text batch should be copied or submitted.
