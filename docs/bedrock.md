# AWS Bedrock configuration

The adapter uses the Bedrock Runtime Converse API. Enable it only after configuring AWS credentials and a model ID available in the chosen region. Use IAM roles/profiles and least-privilege permissions. Keep model IDs and region in environment configuration; never commit credentials.

The default configuration disables Bedrock so local setup does not incur model charges.
