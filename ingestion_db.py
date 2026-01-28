{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "a3ccf8b5-618b-4db3-9b20-52f5e50bb7b1",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "e90efb07-76f0-45fe-a6ae-8ad3fb19bff9",
   "metadata": {},
   "outputs": [],
   "source": [
    "import logging\n",
    "import time\n",
    "import os\n",
    "import warnings\n",
    "warnings.filterwarnings('ignore')\n",
    "from sqlalchemy import create_engine\n",
    "import pandas as pd\n",
    "logging.basicConfig(\n",
    "    filename=r\"logs/ingestion_db.log\",\n",
    "    level=logging.DEBUG,\n",
    "    format= \"%(asctime)s-%(levelname)s-%(message)s\",\n",
    "    filemode=\"a\"\n",
    ")\n",
    "\n",
    "engine=create_engine('sqlite:///hr.db')\n",
    "\n",
    "def ingest_db(df,table_name,engine):\n",
    "    df.to_sql(table_name,con=engine, if_exists='replace',index=True)\n",
    "\n",
    "def load_raw_data():\n",
    "    start= time.time()\n",
    "    path=r\"E:\\Data\\HR_data\"\n",
    "    for file in os.listdir(path):\n",
    "        if file.endswith('.xlsx'):\n",
    "            fullpath= os.path.join(path,file)\n",
    "            df=pd.read_excel(fullpath, sheet_name=0)\n",
    "            logging.info(f'ingesting {file} in db')\n",
    "            ingest_db(df,file[:-5],engine)\n",
    "    end=time.time()\n",
    "    total_time=(end-start)/60\n",
    "    logging.info(\"------ ingestion complete-------\")\n",
    "    logging.info(f'total time taken: {total_time} in minutes')\n",
    "\n",
    "if __name__==\"__main__\":\n",
    "    load_raw_data()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
