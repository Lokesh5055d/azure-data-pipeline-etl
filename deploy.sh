#!/bin/bash

# Azure Data Pipeline ETL Deployment Script
set -e

REPO_NAME="azure-data-pipeline-etl"
REPO_DESCRIPTION="Enterprise-grade ETL pipeline built on Azure cloud platform for processing large-scale data"

echo "🚀 Deploying $REPO_NAME to GitHub..."

# Initialize git repository
git init
git add .
git commit -m "Initial commit: Azure Data Pipeline ETL project

- Complete ETL pipeline using Azure Data Factory
- PySpark transformations in Databricks
- Data Lake Storage Gen2 integration
- Comprehensive monitoring and logging
- Enterprise security features"

# Create GitHub repository
gh repo create $REPO_NAME --public --description "$REPO_DESCRIPTION" --confirm

# Set remote and push
git branch -M main
git remote add origin https://github.com/Lokesh5055d/$REPO_NAME.git
git push -u origin main

echo "✅ Successfully deployed $REPO_NAME to GitHub"
echo "🔗 Repository URL: https://github.com/Lokesh5055d/$REPO_NAME"