\# AWS Three-Tier Architecture



\## Project Overview



Building Scalable, Secure, and High-Performance Web Applications with AWS Three-Tier Architecture.



This project demonstrates the practical implementation of a three-tier feedback application using AWS cloud infrastructure, Nginx, Python Flask, and Amazon RDS MySQL.



\## Architecture



```text

User Browser

&#x20;    |

Public Application Load Balancer

&#x20;    |

Web Tier - EC2 / Nginx

&#x20;    |

Internal Application Load Balancer

&#x20;    |

Application Tier - EC2 / Python Flask

&#x20;    |

Database Tier - Amazon RDS MySQL

```



\## Technologies Used



\- Amazon Web Services (AWS)

\- Amazon VPC

\- Amazon EC2

\- Amazon RDS MySQL

\- Application Load Balancer

\- Internet Gateway

\- NAT Gateway

\- Security Groups

\- Ubuntu Linux

\- Nginx Reverse Proxy

\- Python Flask

\- HTML, CSS and JavaScript

\- Git and GitHub



\## Network Configuration



Region: ap-south-1 (Mumbai)



VPC CIDR: 10.0.0.0/16



| Subnet | CIDR | Availability Zone |

|---|---|---|

| Public-Web-1 | 10.0.0.0/23 | ap-south-1a |

| Public-Web-2 | 10.0.2.0/23 | ap-south-1b |

| Private-App-1 | 10.0.4.0/23 | ap-south-1a |

| Private-App-2 | 10.0.6.0/23 | ap-south-1b |

| Private-DB-1 | 10.0.8.0/23 | ap-south-1a |

| Private-DB-2 | 10.0.10.0/23 | ap-south-1b |



\## Implementation Steps



1\. Created a custom VPC with six subnets across two Availability Zones.

2\. Configured Internet Gateway, NAT Gateway and route tables.

3\. Launched a public EC2 instance and installed Nginx.

4\. Deployed the frontend feedback application.

5\. Launched a private EC2 instance and configured Python Flask.

6\. Created an Amazon RDS MySQL database.

7\. Configured tier-specific security groups.

8\. Created public and internal Application Load Balancers.

9\. Configured Nginx as a reverse proxy.

10\. Performed end-to-end application and database testing.



\## Security Configuration



\- Public ALB: HTTP port 80.

\- Web Tier: HTTP port 80 from Public ALB security group.

\- Internal ALB: HTTP port 80 from Web security group.

\- Application Tier: TCP port 5000 from Internal ALB security group.

\- Database Tier: MySQL port 3306 from Application security group.

\- Restricted SSH access.

\- Database credentials managed using environment variables.

\- TLS certificate verification for database connections.



\## Repository Structure



```text

AWS-Three-Tier-Architecture/

├── README.md

├── app.py

├── index.html

├── nginx.conf

└── requirements.txt

```



\## Application Setup



Install Python dependencies:



```bash

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

```



Configure the required environment variables:



```bash

export DB\_HOST="YOUR\_RDS\_ENDPOINT"

export DB\_USER="YOUR\_DATABASE\_USERNAME"

read -s -p "Database password: " DB\_PASSWORD

export DB\_PASSWORD

```



Download the RDS CA certificate:



```bash

curl -o global-bundle.pem https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem

```



Start the Flask application:



```bash

python3 app.py

```



Replace INTERNAL-ALB-DNS in the Nginx configuration with the actual internal load balancer DNS name before deployment.



\## Testing Results



\- Frontend application: Successful

\- Public Load Balancer: Successful

\- Internal Load Balancer: Successful

\- Nginx Reverse Proxy: Successful

\- Flask API connectivity: Successful

\- Feedback form submission: Successful

\- RDS database integration: Successful

\- End-to-end application testing: Successful



\## Learning Outcomes



\- AWS cloud networking

\- Public and private subnet configuration

\- Linux server administration

\- Application deployment

\- Load balancing

\- Reverse proxy configuration

\- Database connectivity

\- Infrastructure security

\- Application troubleshooting



\## Future Enhancements



\- EC2 Auto Scaling

\- HTTPS using AWS Certificate Manager

\- Multi-AZ database deployment

\- AWS Secrets Manager

\- CloudWatch monitoring

\- CI/CD pipeline using Jenkins or GitHub Actions

\- Infrastructure automation using Terraform



\## Conclusion



Successfully implemented and tested a functional three-tier web application on AWS. This project provided practical experience in cloud infrastructure, networking, Linux administration, application deployment and database integration.



This implementation is a learning environment and requires additional hardening for production use.



\## Acknowledgement



Original project reference:



https://github.com/Vennilavanguvi/Three-Tier-Architecture



The infrastructure configuration, deployment and practical testing were performed as part of my AWS and DevOps learning journey.

