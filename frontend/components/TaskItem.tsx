'use client';

import { useState } from 'react';
import { api } from '@/lib/api';
import { Task } from '@/types';
import { formatDate } from '@/lib/utils';

interface TaskItemProps {
  task: Task;
  onUpdate: () => void;
  onDelete: () => void;
}

export default function TaskItem({ task, onUpdate, onDelete }: TaskItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);
  const [editData, setEditData] = useState({
    title: task.title,
    description: task.description || ''
  });

  const handleEditChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target;
    setEditData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleUpdate = async (e: React.FormEvent) => {
    e.preventDefault();

    // Validation
    if (!editData.title.trim()) {
      alert('Title is required');
      return;
    }

    if (editData.title.length < 1 || editData.title.length > 200) {
      alert('Title must be between 1 and 200 characters');
      return;
    }

    if (editData.description.length > 1000) {
      alert('Description must be no more than 1000 characters');
      return;
    }

    try {
      await api.updateTask(task.userId, task.taskId.toString(), {
        title: editData.title,
        description: editData.description || undefined
      });
      setIsEditing(false);
      onUpdate();
    } catch (error) {
      console.error('Error updating task:', error);
      alert('Failed to update task. Please try again.');
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    setIsDeleting(true);

    try {
      await api.deleteTask(task.userId, task.taskId.toString());
      onDelete();
    } catch (error) {
      console.error('Error deleting task:', error);
      alert('Failed to delete task. Please try again.');
      setIsDeleting(false);
    }
  };

  const toggleCompletion = async () => {
    try {
      await api.toggleTaskCompletion(task.userId, task.taskId.toString(), !task.completed);
      onUpdate();
    } catch (error) {
      console.error('Error toggling task completion:', error);
      alert('Failed to update task status. Please try again.');
    }
  };


  if (isEditing) {
    return (
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-md p-5 mb-4 border border-gray-200 dark:border-gray-700 transition-all duration-200 hover:shadow-lg">
        <form onSubmit={handleUpdate}>
          <div className="mb-4">
            <input
              type="text"
              name="title"
              value={editData.title}
              onChange={handleEditChange}
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-500 dark:placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-lg font-medium"
              required
              maxLength={200}
              placeholder="Task title..."
            />
          </div>
          <div className="mb-5">
            <textarea
              name="description"
              value={editData.description}
              onChange={handleEditChange}
              rows={3}
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-500 dark:placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              maxLength={1000}
              placeholder="Task description..."
            ></textarea>
          </div>
          <div className="flex justify-end space-x-3">
            <button
              type="button"
              onClick={() => setIsEditing(false)}
              className="px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors duration-200"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="px-4 py-2 bg-gradient-to-r from-blue-500 to-indigo-600 text-white rounded-lg hover:from-blue-600 hover:to-indigo-700 transition-all duration-200 transform hover:-translate-y-0.5 hover:shadow-md"
            >
              Save Changes
            </button>
          </div>
        </form>
      </div>
    );
  }

  return (
    <div className={`bg-white dark:bg-gray-800 rounded-xl shadow-sm p-5 mb-4 border-l-4 ${
      task.completed
        ? 'border-l-green-500 bg-green-50 dark:bg-green-900/10'
        : 'border-l-blue-500 bg-white dark:bg-gray-800'
    } transition-all duration-200 hover:shadow-md`}>
      <div className="flex flex-col sm:flex-row sm:items-start">
        <div className="flex items-center mb-3 sm:mb-0 sm:mr-4 flex-shrink-0">
          <div className="relative">
            <input
              id={`complete-${task.taskId}`}
              type="checkbox"
              checked={task.completed}
              onChange={toggleCompletion}
              className="sr-only"
            />
            <label
              htmlFor={`complete-${task.taskId}`}
              className={`flex items-center justify-center w-6 h-6 rounded-full border-2 cursor-pointer transition-all duration-200 ${
                task.completed
                  ? 'bg-gradient-to-r from-green-500 to-emerald-600 border-transparent'
                  : 'border-gray-300 dark:border-gray-600 hover:border-blue-500'
              }`}
            >
              {task.completed && (
                <svg className="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7"></path>
                </svg>
              )}
            </label>
          </div>
        </div>

        <div className="flex-1 min-w-0 mb-3 sm:mb-0">
          <label
            htmlFor={`complete-${task.taskId}`}
            className={`font-medium text-lg cursor-pointer block ${
              task.completed
                ? 'text-gray-500 dark:text-gray-500 line-through'
                : 'text-gray-900 dark:text-white'
            }`}
          >
            {task.title}
          </label>
          {task.description && (
            <p className="text-gray-600 dark:text-gray-400 mt-2 text-base">{task.description}</p>
          )}

          <div className="flex flex-wrap items-center mt-3 gap-3">
            <div className="flex items-center text-sm text-gray-500 dark:text-gray-400">
              <svg className="mr-1.5 h-4 w-4" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              {formatDate(task.createdAt)}
            </div>

            {task.completed && (
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400">
                <svg className="-ml-0.5 mr-1.5 h-2 w-2 text-green-400" fill="currentColor" viewBox="0 0 8 8">
                  <circle cx="4" cy="4" r="3" />
                </svg>
                Completed
              </span>
            )}
          </div>
        </div>

        <div className="flex flex-wrap gap-2 sm:flex-nowrap sm:justify-end">
          <button
            onClick={() => setIsEditing(true)}
            className="px-3 py-2 text-sm font-medium text-blue-600 hover:text-blue-800 dark:text-blue-400 dark:hover:text-blue-300 bg-blue-50 dark:bg-blue-900/20 hover:bg-blue-100 dark:hover:bg-blue-800/30 rounded-lg transition-colors duration-200 flex items-center"
          >
            <svg className="w-4 h-4 mr-1" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
            Edit
          </button>

          <button
            onClick={handleDelete}
            disabled={isDeleting}
            className={`px-3 py-2 text-sm font-medium rounded-lg flex items-center ${
              isDeleting
                ? 'text-gray-400 bg-gray-100 dark:bg-gray-700'
                : 'text-red-600 hover:text-red-800 dark:text-red-400 dark:hover:text-red-300 bg-red-50 dark:bg-red-900/20 hover:bg-red-100 dark:hover:bg-red-800/30'
            } transition-colors duration-200`}
          >
            {isDeleting ? (
              <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-gray-400" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            ) : (
              <svg className="w-4 h-4 mr-1" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            )}
            {isDeleting ? 'Deleting...' : 'Delete'}
          </button>
        </div>
      </div>
    </div>
  );
}