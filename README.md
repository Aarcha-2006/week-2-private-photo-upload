AWS Private Photo Upload System – Week 2

Project Overview

This project demonstrates a secure photo upload system using AWS cloud services. Users can upload photos through a website, and the files are stored in a private Amazon S3 bucket.

AWS Services Used

- Amazon S3: Stores uploaded photos privately.
- AWS Lambda: Generates pre-signed upload URLs.
- Amazon API Gateway: Connects the website to Lambda.
- AWS IAM: Manages permissions securely.

Working Process

1. User selects a photo on the website.
2. Website requests a pre-signed URL from API Gateway.
3. Lambda generates a temporary upload URL.
4. Website uploads the photo directly to S3.
5. The uploaded photo is stored in the "uploads/" folder.

Security Features

- Private S3 bucket.
- Block Public Access.
- Temporary pre-signed upload URLs.
- IAM-based permissions.
- No AWS access keys exposed in browser code.

Learning Outcomes

- S3 bucket configuration.
- AWS Lambda development.
- API Gateway integration.
- Secure file uploads using pre-signed URLs.

Project Status

Photo upload successfully tested. Private access settings and URL expiry verification are pending.
