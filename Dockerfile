FROM python:3.12-slim

ENV STUDENT_SURNAME=Dibrova

WORKDIR /dibrova

COPY env_dibrova.py /dibrova/
COPY 4_dibrova.py /dibrova/

CMD ["/bin/bash"]