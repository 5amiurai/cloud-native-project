#!/bin/bash
# Script to install and run Azurite for Task 3

# Install Azurite if not already installed
if ! command -v azurite &> /dev/null
then
    echo "Azurite not found. Installing via npm..."
    npm install -g azurite
fi

# Start Azurite
echo "Starting Azurite..."
azurite --silent --location ./azurite-data --debug ./azurite-debug.log
