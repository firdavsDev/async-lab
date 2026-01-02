#!/bin/bash

docker build -t async-lab -f docker/Dockerfile .

docker run --rm -it --memory=1g --memory-swap=1g --cpus="1.0" async-lab
