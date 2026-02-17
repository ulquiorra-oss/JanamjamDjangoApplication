from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TextRecord

@csrf_exempt  # Allow POST without CSRF token for simplicity (not recommended for production)
def add_record(request):
    """
    View for /add endpoint
    Adds a new text record to the database
    """
    if request.method == 'POST':
        # Get text from POST data
        text_content = request.POST.get('text', '')
        
        if text_content:
            # Create and save new record
            record = TextRecord.objects.create(content=text_content)
            return HttpResponse(f"""
                <h2>Record Added Successfully!</h2>
                <p>Record ID: {record.id}</p>
                <p>Content: {record.content}</p>
                <p><a href='/add'>Add another record</a></p>
                <p><a href='/show'>View all records</a></p>
            """)
        else:
            return HttpResponse("""
                <h2>Error: No text provided</h2>
                <p><a href='/add'>Try again</a></p>
            """)
    
    # GET request - show form
    html_form = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Add Text Record</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 600px; margin: 0 auto; }
            textarea { width: 100%; padding: 10px; margin: 10px 0; }
            input[type="submit"] { 
                background-color: #4CAF50; 
                color: white; 
                padding: 10px 20px; 
                border: none; 
                cursor: pointer; 
            }
            input[type="submit"]:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Add New Text Record</h1>
            <form method="post">
                <label for="text">Enter your text:</label><br>
                <textarea name="text" rows="5" required></textarea><br>
                <input type="submit" value="Save Record">
            </form>
            <p><a href='/show'>View all records</a></p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_form)

def show_records(request):
    """
    View for /show endpoint
    Displays all records from the database
    """
    # Retrieve all records from database
    records = TextRecord.objects.all()
    
    # Build HTML response
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>All Text Records</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            .record { 
                border: 1px solid #ddd; 
                padding: 15px; 
                margin: 10px 0; 
                border-radius: 5px;
                background-color: #f9f9f9;
            }
            .record-id { 
                color: #666; 
                font-size: 0.9em;
            }
            .record-date { 
                color: #999; 
                font-size: 0.8em;
            }
            .record-content { 
                margin: 10px 0;
                white-space: pre-wrap;
            }
            h1 { color: #333; }
            .no-records { 
                color: #666; 
                font-style: italic; 
                padding: 20px; 
                text-align: center;
            }
            .nav-links { margin: 20px 0; }
            .nav-links a { 
                margin-right: 15px; 
                color: #4CAF50; 
                text-decoration: none;
            }
            .nav-links a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>All Text Records</h1>
            <div class="nav-links">
                <a href='/add'>+ Add New Record</a>
                <a href='/admin'>Admin Panel</a>
            </div>
    """
    
    if records:
        for record in records:
            html_content += f"""
            <div class="record">
                <div class="record-id">Record #{record.id}</div>
                <div class="record-content">{record.content}</div>
                <div class="record-date">Created: {record.created_at.strftime('%Y-%m-%d %H:%M:%S')}</div>
            </div>
            """
    else:
        html_content += """
        <div class="no-records">
            No records found. <a href='/add'>Add your first record!</a>
        </div>
        """
    
    html_content += """
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html_content)
