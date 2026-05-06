from tasks.celery_app import celery_app
#from src.flow_project_ai_mobeng.crews.crew_latihan.crew_latihan import CrewLatihan
#from.src.flow_project_ai_mobeng.crews.content_crew.content_crew import ContentCrew
from src.flow_project_ai_mobeng.crews.file_analyzer.file_analyzer import FileAnalyzer
#from src.flow_project_ai_mobeng.crews.anomali_data.anomali_data import ToolsAnomali
from src.flow_project_ai_mobeng.crews.anomali_data.anomali_data import AnomaliData
from src.flow_project_ai_mobeng.crews.crew_predict.crew_predict import CrewPredict
import logging
import traceback

logger = logging.getLogger(__name__)

@celery_app.task(bind=True, name="research")
def research(self, topic:str):
    self.update_state(state='RUNNING', meta={'current':f'start job for {topic}'})
    try:
        result = CrewLatihan().crew().kickoff_async(inputs={"topic":topic})
        return str(result)
    except Exeption as e:
        logger.error(f"Task failed with error: {e}\n{traceback.format_exc()}")

@celery_app.task(bind=True, name="file-txt-analyzer")
def file_txt_analyzer(self,file:str):
    self.update_state(state ="RUNNING",meta={'current':f'start job for:{file}'}
    )

    try:
        result = FileAnalyzer().crew().kickoff(inputs={
            "file": file
        })

        return result.raw
    except Exception as e:
        logger.error(f'Task failed with error: {e}\n{traceback.format_exc()}')
        raise e

@celery_app.task(bind=True, name="deteksi-anomali-excel")
def deteksi_anomali_excel(self, file:str):
    self.update_state(state ="RUNNING",meta={'current':f'start job for:{file}'}
    )

    try:
        result = ToolsAnomali().crew().kickoff(inputs={
            "file": file
        })

        return result.raw
    except Exception as e:
        logger.error(f'Task failed with error: {e}\n{traceback.format_exc()}')
        raise e

@celery_app.task(bind=True, name ="predict-excel")
def predict_excel(self, file:str):
    self.update_state(state ="RUNNING",meta={'current':f'start job for:{file}'}
    )

    try:
        result = CrewPredict().crew().kickoff(inputs={
            "file": file
        })
        return str(result)
    except Exception as e:
        logger.error(f'Task failed with error: {e}\n{traceback.format_exc()}')
        raise