SELECT ID 
    , FIRST_NAME
    , LAST_NAME
    , birthdate
FROM {{ source('staging', 'customers') }}
