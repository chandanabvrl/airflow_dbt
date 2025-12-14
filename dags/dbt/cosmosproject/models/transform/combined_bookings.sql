{{ dbt_utils.union_relations(
    relations=[source('staging', 'bookings_1'), source('staging', 'bookings_2')]
) }}
