DELIMITER //

CREATE PROCEDURE findLatestVersion(
    IN questionId INTEGER
)
BEGIN
    WITH RECURSIVE version_chain AS (
        -- Base case: start from the given question
        SELECT id, name, childId
        FROM questions
        WHERE id = questionId

        UNION ALL

        -- Recursive step: follow childId to the next version
        SELECT q.id, q.name, q.childId
        FROM questions q
        INNER JOIN version_chain vc ON q.id = vc.childId
    )
    -- The latest version is the one with no child
    SELECT id, name, childId
    FROM version_chain
    WHERE childId IS NULL;
END//

DELIMITER ;
