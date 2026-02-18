from ETL.Extractor import Extractor
from ETL.Transformer import Transformer
from ETL.Loader import Loader
from typing import Dict, Any
from celery import shared_task
import os
from django.conf import settings


class Pipeline:
    """Orchestrate the entire ETL process"""
    def __init__(self, json_file_path: str):
        self.json_file_path = json_file_path
        self.extractor = None
        self.raw_data = None
        self.transformer = None
        self.loader = None
        self.pipeline_data = {
            'extraction': None,
            'transformation': None,
            'loading': None,
        }
    
    def run(self) -> Dict[str, Any]:
        """
        Execute the complete ETL pipeline
        
        Returns:
            Dictionary with pipeline execution results
        """
        try:
            # Extract
            self.__extract()
            
            # Transform
            self.__transform()
            
            # Load
            self.__load()
            
            return self.get_pipeline_summary()
        
        except Exception as e:
            raise Exception(f"Pipeline execution failed: {str(e)}")
    
    def __extract(self) -> Dict[str, Any]:
        """Extract data from JSON file"""
        try:
            self.extractor = Extractor(self.json_file_path)
            self.raw_data = self.extractor.extract()
            
            self.pipeline_data['extraction'] = {
                'status': 'success',
                'records_extracted': len(self.raw_data),
            }
            
            return self.pipeline_data['extraction']
        
        except Exception as e:
            self.pipeline_data['extraction'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise
    
    def __transform(self) -> Dict[str, Any]:
        """Transform extracted data"""
        try:
            if self.extractor is None:
                raise ValueError("Extraction not performed yet. Call extract() first.")
            
            
            self.transformer = Transformer(self.raw_data)
            df = self.transformer.transform()
            
            stats = self.transformer.get_statistics()
            
            self.pipeline_data['transformation'] = {
                'status': 'success',
                'records_transformed': len(df),
                'statistics': stats,
            }
            
            return self.pipeline_data['transformation']
        
        except Exception as e:
            self.pipeline_data['transformation'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise
    
    def __load(self) -> Dict[str, Any]:
        """Load transformed data into database"""
        try:
            if self.transformer is None:
                raise ValueError("Transformation not performed yet. Call transform() first.")
            
            df = self.transformer.df
            self.loader = Loader(df)
            load_status = self.loader.load()
            
            self.pipeline_data['loading'] = {
                'status': 'success',
                'details': load_status,
            }
            
            return self.pipeline_data['loading']
        
        except Exception as e:
            self.pipeline_data['loading'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise
    
    def get_pipeline_summary(self) -> Dict[str, Any]:
        """Get complete pipeline execution summary"""
        return {
            'pipeline_status': 'completed',
            'extraction': self.pipeline_data['extraction'],
            'transformation': self.pipeline_data['transformation'],
            'loading': self.pipeline_data['loading'],
        }


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3})
def run_etl_pipeline(self, json_file_path: str = None):
    """
    Celery task to run the ETL pipeline asynchronously
    
    Args:
        json_file_path: Path to the JSON file to process
        
    Returns:
        Dictionary with pipeline execution results
    """
    try:
        # Default to Sales_Data.json in project root if not provided
        if not json_file_path:
            json_file_path = os.path.join(settings.BASE_DIR, 'Sales_Data.json')
        
        if not os.path.exists(json_file_path):
            raise FileNotFoundError(f'File not found: {json_file_path}')
        
        # Execute pipeline
        pipeline = Pipeline(json_file_path)
        result = pipeline.run()
        
        return result
    
    except Exception as e:
        raise Exception(f"ETL Pipeline execution failed: {str(e)}")