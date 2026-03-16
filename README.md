# Desk Booking System

Microservice architecture for office workspace booking.

Services:
- workspace-service
- booking-service

Contracts:
- OpenAPI specifications located in /spec






workspace-service:
'''
openapi-generator generate \
-i spec/workspace-service-api.yml \
-g python-fastapi \
-o workspace-service
'''

booking-service:
'''
openapi-generator generate \
-i spec/booking-service-api.yml \
-g python-fastapi \
-o booking-service
'''
