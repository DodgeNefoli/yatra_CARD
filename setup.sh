#!/bin/bash
# Quick setup script for YatraCard prototype

echo "==================================="
echo "YatraCard Setup Script"
echo "==================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔗 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "==================================="
echo "✅ Setup Complete!"
echo "==================================="
echo ""
echo "Next steps:"
echo "1. Create sample data (optional):"
echo "   python manage.py shell < setup_data.py"
echo ""
echo "2. Start the development server:"
echo "   python manage.py runserver"
echo ""
echo "3. Test the API:"
echo "   curl http://localhost:8000/api/users/"
echo ""
echo "4. Access admin panel (after creating superuser):"
echo "   python manage.py createsuperuser"
echo "   Visit: http://localhost:8000/admin/"
echo ""
