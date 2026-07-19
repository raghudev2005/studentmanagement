import { Component, OnInit } from '@angular/core';
import { Student } from './student.model';
import { StudentService } from './student.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css'],
})
export class AppComponent implements OnInit {
  students: Student[] = [];
  selectedStudent: Student | null = null;
  formModel: Partial<Student> = {
    first_name: '',
    last_name: '',
    email: '',
    grade: 'A',
  };
  errorMessage: string | null = null;

  constructor(private studentService: StudentService) {}

  ngOnInit(): void {
    this.loadStudents();
  }

  loadStudents(): void {
    this.studentService.list().subscribe({
      next: (items) => {
        this.students = items;
      },
      error: () => {
        this.errorMessage = 'Unable to load students. Is the backend running?';
      },
    });
  }

  saveStudent(): void {
    if (!this.formModel.first_name || !this.formModel.last_name || !this.formModel.email) {
      this.errorMessage = 'Please provide first name, last name, and email.';
      return;
    }

    const payload = {
      first_name: this.formModel.first_name,
      last_name: this.formModel.last_name,
      email: this.formModel.email,
      grade: this.formModel.grade || 'A',
    };

    if (this.selectedStudent) {
      this.studentService.update(this.selectedStudent.id, payload).subscribe({
        next: () => {
          this.resetForm();
          this.loadStudents();
        },
        error: () => {
          this.errorMessage = 'Update failed.';
        },
      });
      return;
    }

    this.studentService.create(payload).subscribe({
      next: () => {
        this.resetForm();
        this.loadStudents();
      },
      error: () => {
        this.errorMessage = 'Unable to add new student.';
      },
    });
  }

  editStudent(student: Student): void {
    this.selectedStudent = student;
    this.formModel = { ...student };
    this.errorMessage = null;
  }

  deleteStudent(student: Student): void {
    this.studentService.delete(student.id).subscribe({
      next: () => {
        this.loadStudents();
      },
      error: () => {
        this.errorMessage = 'Unable to delete student.';
      },
    });
  }

  resetForm(): void {
    this.selectedStudent = null;
    this.formModel = { first_name: '', last_name: '', email: '', grade: 'A' };
    this.errorMessage = null;
  }
}
