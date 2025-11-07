erDiagram
    users {
        INTEGER id PK
        TEXT email UK
        TEXT username
        TEXT password_hash
        TEXT salt
        TEXT role
        TIMESTAMP created_at
        TIMESTAMP last_login
        BOOLEAN is_google_auth
    }

    user_profiles {
        INTEGER id PK
        INTEGER user_id FK
        TEXT full_name
        TEXT profile_picture_url
    }

    features {
        INTEGER id PK
        TEXT feature_name
        TEXT description
        TEXT category
        BOOLEAN is_active
        TIMESTAMP created_at
    }

    image_data {
        INTEGER id PK
        TEXT filename
        TEXT original_path
        TEXT processed_path
        TEXT image_type
        INTEGER width
        INTEGER height
        REAL file_size
        TIMESTAMP uploaded_at
        INTEGER uploaded_by FK
    }

    datasets {
        INTEGER id PK
        TEXT dataset_name
        TEXT description
        TEXT dataset_type
        TEXT dataset_path
        INTEGER total_images
        TEXT categories
        TIMESTAMP created_at
        INTEGER created_by FK
    }

    analysis_history {
        INTEGER id PK
        INTEGER user_id FK
        INTEGER image_id FK
        TEXT prediction
        REAL confidence
        TEXT analysis_details
        TIMESTAMP analysis_date
        TEXT model_version
    }

    users ||--|| user_profiles : "1-1"
    users ||--o{ image_data : "1-many"
    users ||--o{ datasets : "1-many"
    users ||--o{ analysis_history : "1-many"
    image_data ||--o{ analysis_history : "1-many"
    datasets ||--o{ image_data : "1-many"