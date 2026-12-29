import json
import boto3
import uuid

s3 = boto3.client(
    "s3",
    region_name="ap-south-1",
    endpoint_url="https://s3.ap-south-1.amazonaws.com"
)

BUCKET_NAME = 'aarcha-private-uploads-2026'

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))

        filename = body.get('fileName', 'photo.jpg')
        content_type = body.get('contentType', 'image/jpeg')

        extension = filename.rsplit('.', 1)[-1]
        key = f"uploads/{uuid.uuid4()}.{extension}"

        url = s3.generate_presigned_url(
            'put_object',
            Params={
                'Bucket': 'aarcha-private-uploads-2026',
                'Key': key,
                'ContentType': content_type
            },
            ExpiresIn=300
        )

        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'uploadUrl': url,
                'key': key
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
                
           
       