Genre: technical doc paragraph

In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.
